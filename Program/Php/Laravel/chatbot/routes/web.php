<?php
     use App\Http\Controllers\ChatbotController;
     use Illuminate\Support\Facades\Route;

     Route::get('/chatbot', [ChatbotController::class, 'index'])->name('chatbot.index');
     Route::post('/chatbot/respond', [ChatbotController::class, 'respond'])->name('chatbot.respond');

     // Redirect root to chatbot
     Route::get('/', function () {
         return redirect('/chatbot');
     });