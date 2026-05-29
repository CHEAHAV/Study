import uvicorn
import os
from fastapi import FastAPI, Request
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters
# Added handle_menu_click to the imports
from bot_logic import conv_handler, my_info, admin_list, handle_menu_click
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

# Build the Telegram Application
tg_app = Application.builder().token(os.getenv("BOT_TOKEN")).build() # type: ignore

# --- REGISTER HANDLERS ---

# 1. The Conversation (Registration & OTP)
tg_app.add_handler(conv_handler)

# 2. The Button Clicks (Handles the text from your menu buttons)
# This catches any text that isn't a command and sends it to your logic
tg_app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_menu_click))

# 3. Traditional Commands (Optional, good to keep as backup)
tg_app.add_handler(CommandHandler("myinfo", my_info))
tg_app.add_handler(CommandHandler("admin", admin_list))

@app.post("/webhook")
async def handle_webhook(request: Request):
    """Processes updates sent from Telegram via webhook"""
    data = await request.json()
    update = Update.de_json(data, tg_app.bot)
    await tg_app.process_update(update)
    return {"ok": True}

@app.on_event("startup")
async def on_startup():
    """Runs when the FastAPI server starts up"""
    await tg_app.initialize()
    webhook_url = f"{os.getenv('WEBHOOK_URL')}/webhook"
    await tg_app.bot.set_webhook(url=webhook_url)
    await tg_app.start()

    bot_info = await tg_app.bot.get_me()
    bot_username = bot_info.username
    
    print("\n" + "="*50)
    print("🚀 BOT SERVER IS NOW ONLINE")
    print(f"🤖 Bot Name: @{bot_username}")
    print(f"🌐 Webhook: {webhook_url}")
    print(f"🔗 Registration Link: https://t.me/{bot_username}?start=OFFICE_SCAN")
    print("="*50 + "\n")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)