<?php

use Illuminate\Http\Request;
use Illuminate\Support\Facades\Route;
use App\Http\Controllers\PostController;

Route::middleware('auth:api')->group(function () {
    Route::get('posts', [PostController::class, 'index'])->middleware('can:access-user');
    Route::post('posts', [PostController::class, 'store'])->middleware('can:access-editor');
    Route::delete('posts/{id}', [PostController::class, 'destroy'])->middleware('can:access-admin');
});