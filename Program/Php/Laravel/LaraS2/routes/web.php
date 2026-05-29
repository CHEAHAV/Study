<?php

use App\Http\Controllers\pageController;
use App\Http\Controllers\PostController;
use Illuminate\Support\Facades\Route;

// Route::get('/', function(){return view('home');});

Route::get('/', [pageController::class, 'home']);
Route::get('/about',[pageController::class, 'about']);
Route::get('/contact',[pageController::class, 'contact']);
// Route::get('/post',[PostController::class, 'index']);
Route::resource('posts',PostController::class);