<?php
namespace App\Http\Controllers\Api;
use App\Http\Controllers\Controller;
use App\Models\Task;
use Illuminate\Http\Request;
use Illuminate\Validation\Rule;

class TaskController extends Controller
{
    public function index(Request $request) {
        $query = Task::query()->orderBy('due_at');
        if ($request->filled('status')) $query->where('status', $request->string('status'));
        return response()->json(['data'=>$query->limit(200)->get()]);
    }
    public function store(Request $request) {
        $data = $request->validate(['title'=>'required|string|max:240','due_at'=>'required|date','language'=>'nullable|string|max:30','status'=>['nullable',Rule::in(['pending','completed','cancelled'])]]);
        $task = Task::create($data + ['status'=>$data['status'] ?? 'pending']);
        return response()->json(['data'=>$task], 201);
    }
    public function update(Request $request, Task $task) {
        $data = $request->validate(['title'=>'sometimes|required|string|max:240','due_at'=>'sometimes|required|date','language'=>'nullable|string|max:30','status'=>['sometimes',Rule::in(['pending','completed','cancelled'])]]);
        $task->update($data); return response()->json(['data'=>$task->fresh()]);
    }
    public function destroy(Task $task) { $task->delete(); return response()->json(['message'=>'Task deleted']); }
}
