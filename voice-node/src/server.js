import express from 'express';
import cors from 'cors';
import dotenv from 'dotenv';
dotenv.config();
const app=express(); app.use(cors()); app.use(express.json({limit:'1mb'}));
const PORT=process.env.PORT||3001;
const AI=process.env.AI_SERVICE_URL||'http://127.0.0.1:8001';
const LARAVEL=process.env.LARAVEL_API_URL||'http://127.0.0.1:8000/api';
app.get('/health',(_,res)=>res.json({status:'ok',service:'karyomi-voice-gateway'}));
app.post('/api/voice/command',async(req,res)=>{
  try{
    const {text,language='English',timezone='Asia/Kolkata'}=req.body||{};
    if(typeof text!=='string'||!text.trim()) return res.status(422).json({error:'text is required'});
    const ai=await fetch(`${AI}/v1/intent`,{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({text,language,timezone})});
    if(!ai.ok) throw new Error(`AI service returned ${ai.status}`);
    const intent=await ai.json();
    if(intent.clarification_required) return res.json({action:'clarify',...intent});
    if(intent.intent==='create_task'){
      const dueAt=intent.date&&intent.time?`${intent.date}T${intent.time}:00+05:30`:null;
      if(!dueAt) return res.json({action:'clarify',question:intent.question||'What time should I remind you?',...intent});
      // Persist through Laravel when available; return a structured task either way.
      const taskPayload={title:intent.task_title,due_at:dueAt,language:intent.language,status:'pending'};
      try{const saved=await fetch(`${LARAVEL}/tasks`,{method:'POST',headers:{'content-type':'application/json','accept':'application/json'},body:JSON.stringify(taskPayload)});if(saved.ok){const body=await saved.json();return res.json({action:'create_task',task:body.data||body,intent})}}catch{}
      return res.json({action:'create_task',task:{...taskPayload,id:crypto.randomUUID()},intent,local_only:true});
    }
    if(intent.intent==='list_tasks') return res.json({action:'list_tasks',...intent});
    if(intent.intent==='complete_task') return res.json({action:'complete_task',...intent});
    return res.json({action:'unknown',message:'I did not fully understand. Could you say that another way?',...intent});
  }catch(err){res.status(502).json({error:'Voice processing is temporarily unavailable',detail:err.message})}
});

app.post('/api/assistant/chat',async(req,res)=>{
  try{
    const {message,language='English',profile={},tasks=[]}=req.body||{};
    if(typeof message!=='string'||!message.trim()) return res.status(422).json({error:'message is required'});
    const ai=await fetch(`${AI}/v1/chat`,{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({message,language,profile,tasks})});
    if(!ai.ok) throw new Error(`AI service returned ${ai.status}`);
    return res.json(await ai.json());
  }catch(err){return res.status(502).json({error:'Assistant service is temporarily unavailable',detail:err.message})}
});

app.listen(PORT,()=>console.log(`KARYOMI voice gateway listening on ${PORT}`));
