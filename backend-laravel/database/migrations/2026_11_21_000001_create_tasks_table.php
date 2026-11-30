<?php
use Illuminate\Database\Migrations\Migration;
use Illuminate\Database\Schema\Blueprint;
use Illuminate\Support\Facades\Schema;
return new class extends Migration {
    public function up(): void { Schema::create('tasks', function (Blueprint $table) { $table->id(); $table->string('title',240); $table->timestampTz('due_at'); $table->string('language',30)->default('English'); $table->string('status',20)->default('pending')->index(); $table->timestampsTz(); }); }
    public function down(): void { Schema::dropIfExists('tasks'); }
};
