from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
import re
from typing import Optional, Literal
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="KARYOMI AI Intent Service", version="0.1.0")
TZ = ZoneInfo("Asia/Kolkata")

class ParseRequest(BaseModel):
    text: str = Field(min_length=1, max_length=2000)
    language: str = "English"
    timezone: str = "Asia/Kolkata"

class IntentResult(BaseModel):
    intent: str
    task_title: Optional[str] = None
    date: Optional[str] = None
    time: Optional[str] = None
    language: str
    status: Optional[str] = None
    confidence: float = 0.0
    clarification_required: bool = False
    question: Optional[str] = None

CREATE_MARKERS = ["remind me to", "remember to", "add task", "remind me", "yaad dilana", "याद दिलाना", "याद दिलाओ", "યાદ અપાવજો", "आठवण करून दे", "आठवण करून द्या"]
LIST_MARKERS = ["what do i need", "my tasks", "show tasks", "today's tasks", "what are my tasks", "आज के काम", "आजची कामे", "આજના કામ"]
COMPLETE_MARKERS = ["completed", "complete", "done", "finished", "हो गया", "पूरा कर", "પૂર્ણ થયું", "झालं", "पूर्ण झाले"]

@app.get("/health")
def health():
    return {"status": "ok", "service": "karyomi-ai"}

@app.post("/v1/intent", response_model=IntentResult)
def parse_intent(req: ParseRequest):
    text = req.text.strip(); low = text.lower(); now = datetime.now(TZ)
    lang = req.language
    if any(x in low for x in LIST_MARKERS):
        return IntentResult(intent="list_tasks", language=lang, confidence=.96)
    if any(x in low for x in COMPLETE_MARKERS):
        title = re.sub(r"(?i)(i have |i've |please )?(completed|complete|done|finished|mark as completed|हो गया|पूरा कर दिया|पूर्ण થયું|झालं)", "", text).strip(" .!,:-")
        return IntentResult(intent="complete_task", task_title=title or None, language=lang, confidence=.75, clarification_required=not bool(title), question="Which task have you completed?")
    is_create = any(x in low for x in CREATE_MARKERS) or any(x in low for x in ["pay karna hai", "करना है", "करना हैं", "करवाना है", "करायचे आहे", "કરવાનું છે"])
    if not is_create:
        return IntentResult(intent="unknown", language=lang, confidence=.25, clarification_required=True, question="Would you like to create, view or complete a task?")
    title = text
    for marker in sorted(CREATE_MARKERS, key=len, reverse=True):
        idx = low.find(marker)
        if idx >= 0:
            title = text[idx+len(marker):].strip(" .,!:-"); break
    # Remove simple date/time phrases from the task label.
    title = re.sub(r"(?i)\b(on|at)\s+(the\s+)?(\d{1,2}(st|nd|rd|th)?|\d{1,2}:\d{2}\s*(am|pm)?).*$", "", title).strip(" .,!:-")
    title = re.sub(r"(?i)\b(today|tomorrow|tonight|tomorrow morning|tomorrow evening)\b", "", title).strip(" .,!:-")
    title = re.sub(r"(?i)\b(kal|aaj|parso|कल|आज|કાલે|આજે|उद्या|आज)\b.*$", "", title).strip(" .,!:-") or text
    due_date = None; due_time = None
    if re.search(r"\b(today|aaj|आज|આજે)\b", low): due_date = now.date()
    elif re.search(r"\b(tomorrow|kal|कल|કાલે|उद्या)\b", low): due_date = (now+timedelta(days=1)).date()
    elif re.search(r"\b(day after tomorrow|परसों|परवा)\b", low): due_date = (now+timedelta(days=2)).date()
    day_match = re.search(r"\b(?:on\s+)?(?:the\s+)?(\d{1,2})(?:st|nd|rd|th)?\b", low)
    if day_match:
        day = int(day_match.group(1))
        if day > 31:
            return IntentResult(intent="create_task", task_title=title, language=lang, confidence=.2, clarification_required=True, question="I couldn't understand that date. Please say the day and month again.")
        if 1 <= day <= 31:
            year, month = now.year, now.month
            if day < now.day: month += 1
            if month > 12: month, year = 1, year+1
            try:
                from datetime import date
                due_date = date(year, month, day)
            except ValueError:
                return IntentResult(intent="create_task", task_title=title, language=lang, confidence=.2, clarification_required=True, question="That date does not exist. Could you repeat it?")
    tm = re.search(r"\b(\d{1,2})(?::(\d{2}))?\s*(am|pm)\b", low)
    if tm:
        hour=int(tm.group(1)); minute=int(tm.group(2) or 0); ap=tm.group(3)
        if ap=="pm" and hour<12: hour+=12
        if ap=="am" and hour==12: hour=0
        if hour<24 and minute<60: due_time=f"{hour:02d}:{minute:02d}"
    if re.search(r"\b(morning|subah|सुबह|સવારે|सकाळी)\b", low): due_time="09:00"
    if re.search(r"\b(evening|shaam|शाम|સાંજે|संध्याकाळी)\b", low): due_time="18:00"
    if not due_date:
        return IntentResult(intent="create_task", task_title=title, language=lang, confidence=.55, clarification_required=True, question="What date should I remind you? Please say today, tomorrow, or a date.")
    return IntentResult(intent="create_task", task_title=title, date=due_date.isoformat(), time=due_time, language=lang, status="pending", confidence=.78, clarification_required=not bool(due_time), question="What time would you like me to remind you?")

# Optional LLM-backed assistant. Without an API key, provide safe local productivity guidance.
from pydantic import BaseModel, Field
import os, json, urllib.request, urllib.error
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=6000)
    language: str = "English"
    profile: dict = Field(default_factory=dict)
    tasks: list[dict] = Field(default_factory=list)

class ChatResponse(BaseModel):
    reply: str
    provider: str

@app.post("/v1/chat", response_model=ChatResponse)
def assistant_chat(req: ChatRequest):
    api_key = os.getenv("OPENAI_API_KEY", "").strip()
    model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    if api_key:
        payload = {
            "model": model,
            "messages": [
                {"role": "system", "content": "You are KARYOMI, a supportive, practical multilingual personal assistant. Reply in the user's selected language when possible. Help with planning, career guidance, learning and problem-solving. Be clear about uncertainty, do not claim to have performed actions, and do not provide professional medical/legal/financial determinations. Keep answers actionable and concise. Context supplied by the user: " + json.dumps({"profile": req.profile, "tasks": req.tasks}, ensure_ascii=False)},
                {"role": "user", "content": req.message}
            ],
            "temperature": 0.4
        }
        request = urllib.request.Request("https://api.openai.com/v1/chat/completions", data=json.dumps(payload).encode(), headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}, method="POST")
        try:
            with urllib.request.urlopen(request, timeout=25) as response:
                body = json.loads(response.read().decode())
            answer = body.get("choices", [{}])[0].get("message", {}).get("content", "")
            if answer:
                return ChatResponse(reply=answer, provider=model)
        except Exception:
            pass
    q = req.message.lower()
    if any(w in q for w in ["career", "job", "resume", "interview", "કરિયર", "नौकरी"]):
        answer = "Career guidance: choose one target role, map your strongest skills to its requirements, prepare one demonstrable project, and tailor your resume around measurable outcomes. Tell me the role and your current experience and I can make a focused plan."
    elif any(w in q for w in ["learn", "study", "python", "ai", "શીખ", "सीख"]):
        answer = "Learning plan: define one outcome for this week, study in focused 25-minute sessions, build a tiny working example, and explain it in your own words. Practice and feedback matter more than collecting courses."
    elif any(w in q for w in ["plan", "priority", "priorit", "today", "યોજના", "योजना"]):
        answer = f"You have {len(req.tasks)} open tasks in the context I received. Start with the highest-priority item or nearest deadline. Break work longer than an hour into smaller steps, and leave a buffer for interruptions."
    else:
        answer = "I can help you think through a problem, make a plan, learn a skill, or prepare for a career goal. Share the outcome you want, any constraints, and what you have tried so far. For open-ended factual answers, configure an AI provider API key in the Python service."
    return ChatResponse(reply=answer, provider="local-fallback")
