<?php
     namespace App\Http\Controllers;

     use Illuminate\Http\Request;

     class ChatbotController extends Controller
     {
         public function index()
         {
             return view('chatbot');
         }

         public function respond(Request $request)
         {
             $userMessage = strtolower(trim($request->input('message')));
             
             $responses = [
                 'hello' => 'Hi there! How can I assist you today?',
                 'how are you' => 'I am doing great, thanks for asking! How about you?',
                 'bye' => 'Goodbye! Have a great day!',
                 'help' => 'I am here to help! Try asking about the weather, time, or just say hi!',
                 'weather' => 'I can check the weather for you! Please tell me your location.',
                 'time' => 'I can tell you the current time! What timezone are you in?'
             ];

             $response = $responses[$userMessage] ?? "Sorry, I don't understand that. Try saying 'hello', 'help', or 'bye'.";
             
             return response()->json(['response' => $response]);
         }
     }