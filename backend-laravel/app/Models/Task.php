<?php
namespace App\Models;
use Illuminate\Database\Eloquent\Model;
class Task extends Model
{
    protected $fillable = ['title','due_at','language','status'];
    protected $casts = ['due_at'=>'datetime'];
}
