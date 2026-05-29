<?php

use Illuminate\Support\Facades\Route;

Route::get('/', function () {
    return view('welcome');
});

Route::middleware(['auth'])->group(function () {
    Route::get('/dashboard', function () {
        return view('dashboard');
    })->name('dashboard');

    Route::get('/premium-content', function () {
        return view('premium');
    })->name('premium');
});

Route::get('/no-access', function () {
    return view('no-access');
})->name('no-access');

require __DIR__ . '/auth.php';
