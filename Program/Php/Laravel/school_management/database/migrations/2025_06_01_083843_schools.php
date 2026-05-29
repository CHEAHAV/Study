<?php

use Illuminate\Database\Migrations\Migration;
use Illuminate\Database\Schema\Blueprint;
use Illuminate\Support\Facades\Schema;

return new class extends Migration
{
    /**
     * Run the migrations.
     */
    public function up(): void
    {
        
        Schema::create('schools', function (Blueprint $table) {
            $table-> id();
            $table->string('code',100)->unique();
            $table->string('name',100);
            $table->string('gender',10);
            $table->string('address',100);
            $table->string('course',50);
            $table->time('start_time');
            $table->time('end_time');
            $table->double('price');
            $table->string('day',100);
            $table->string('phone',50);
            $table->text('photo');
            $table->dateTime('start_course');
            $table->dateTime('end_course');
            $table->string('place',100);
            $table->timestamps();
        });
    }

    /**
     * Reverse the migrations.
     */
    public function down(): void
    {
         Schema::dropIfExists('schools');
    }
};
