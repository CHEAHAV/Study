<?php

use Illuminate\Support\Facades\Route;
use App\Http\Controllers\AuthController;
use App\Http\Controllers\SchoolController;
use Illuminate\Container\Attributes\Auth;

Route::get('/',[AuthController::class, 'register'])->name('logins.register');
Route::post('/register',[AuthController::class, 'register_submit'])->name('register_submit');

Route::get('/login',[AuthController::class, 'login'])->name('logins.login');
Route::post('/login/login_submit/',[AuthController::class, 'login_submit'])->name('login_submit');

Route::get('/logout',[AuthController::class, 'logout'])->name('logins.logout')->middleware('auth');

Route::get('school/show/',[SchoolController::class, 'show'])->name('schools.show')->middleware('auth');

Route::get('school/create',[SchoolController::class, 'create'])->name('schools.create')->middleware('auth');
Route::post('school/create/create_submit/',[SchoolController::class, 'create_submit'])->name('schools.create_submit')->middleware('auth');

Route::get('school/update/{id}/',[SchoolController::class, 'update'])->name('schools.update')->middleware('auth');
Route::post('school/udate/update_submit/{id}/',[SchoolController::class,'update_submit'])->name('schools.update_submit')->middleware('auth');

Route::get('school/delete/{id}/',[SchoolController::class,'delete'])->name('schools.delete')->middleware('auth');