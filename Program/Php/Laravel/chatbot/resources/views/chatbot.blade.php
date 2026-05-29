<!DOCTYPE html>
     <html lang="en">
     <head>
         <meta charset="UTF-8">
         <meta name="viewport" content="width=device-width, initial-scale=1.0">
         <title>Simple Laravel Chatbot</title>
         <script src="https://code.jquery.com/jquery-3.6.0.min.js"></script>
         <style>
             .chat-container {
                 max-width: 600px;
                 margin: 20px auto;
                 border: 1px solid #ccc;
                 padding: 20px;
                 border-radius: 8px;
             }
             .chat-messages {
                 height: 300px;
                 overflow-y: scroll;
                 margin-bottom: 20px;
                 padding: 10px;
                 border: 1px solid #eee;
             }
             .message {
                 margin: 10px 0;
                 padding: 8px;
                 border-radius: 5px;
             }
             .user-message {
                 background-color: #e3f2fd;
                 margin-left: 20%;
                 padding-left: 10px;
             }
             .bot-message {
                 background-color: #f5f5f5;
                 margin-right: 20%;
                 padding-left: 10px;
             }
             .input-area {
                 display: flex;
                 gap: 10px;
             }
             input[type="text"] {
                 flex: 1;
                 padding: 8px;
                 border-radius: 5px;
                 border: 1px solid #ccc;
             }
             button {
                 padding: 8px 15px;
                 border-radius: 5px;
                 border: none;
                 background-color: #2196f3;
                 color: white;
                 cursor: pointer;
             }
         </style>
     </head>
     <body>
         <div class="chat-container">
             <div class="chat-messages" id="chat-messages">
                 <div class="message bot-message">Welcome to the Laravel Chatbot! Type 'help' to see what I can do.</div>
             </div>
             <div class="input-area">
                 <input type="text" id="user-input" placeholder="Type your message...">
                 <button onclick="sendMessage()">Send</button>
             </div>
         </div>

         <script>
             function sendMessage() {
                 const input = document.getElementById('user-input');
                 const message = input.value.trim();
                 if (!message) return;

                 // Add user message to chat
                 const chatMessages = document.getElementById('chat-messages');
                 const userMessage = document.createElement('div');
                 userMessage.className = 'message user-message';
                 userMessage.textContent = message;
                 chatMessages.appendChild(userMessage);

                 // Send message to server
                 $.ajax({
                     url: '{{ route("chatbot.respond") }}',
                     method: 'POST',
                     data: {
                         message: message,
                         _token: '{{ csrf_token() }}'
                     },
                     success: function(response) {
                         const botMessage = document.createElement('div');
                         botMessage.className = 'message bot-message';
                         botMessage.textContent = response.response;
                         chatMessages.appendChild(botMessage);
                         chatMessages.scrollTop = chatMessages.scrollHeight;
                     }
                 });

                 input.value = '';
                 chatMessages.scrollTop = chatMessages.scrollHeight;
             }

             // Allow sending message with Enter key
             document.getElementById('user-input').addEventListener('keypress', function(e) {
                 if (e.key === 'Enter') {
                     sendMessage();
                 }
             });
         </script>
     </body>
     </html>