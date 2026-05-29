<?php

use App\Http\Controllers\BookController;
use Illuminate\Support\Facades\Route;

Route::get('/', function () {
    return view('welcome');
});

Route::get('/books/create/', function(){
    return view('books.create');
})->name('books.create');

Route::post('/books/store/',[BookController::class,'store'])->name('books.store');

Route::get('/books/show/',[BookController::class,'show'])->name('books.show');

Route::get('/books/edit/{id}/',[BookController::class,'edit'])->name('books.edit');

Route::post('/books/update/{id}/',[BookController::class,'update'])->name('books.update');

Route::get('/books/delete/{id}',[BookController::class,'delete'])->name('books.delete');
