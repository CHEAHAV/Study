import asyncio
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
from database import get_connection

TOKEN = "8700843238:AAEUGwMBXgly7-FVoIQ8RWjBG7cUlZpIxxw"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = str(update.effective_chat.id)
    await update.message.reply_text(f"Hello! Your Telegram ID is: {user_id}. Please use this ID or your registered phone to login via QR.")

async def my_info(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = str(update.effective_chat.id)
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT name, phone FROM customers WHERE telegram_id = %s", (user_id,))
    user = cur.fetchone()
    cur.close()
    conn.close()

    if user:
        await update.message.reply_text(f"👤 Name: {user[0]}\n📞 Phone: {user[1]}")
    else:
        await update.message.reply_text("You are not registered in our system yet.")

if __name__ == '__main__':
    application = ApplicationBuilder().token(TOKEN).build()
    application.add_handler(CommandHandler('start', start))
    application.add_handler(CommandHandler('myinfo', my_info))
    print("Bot is running...")
    application.run_polling()