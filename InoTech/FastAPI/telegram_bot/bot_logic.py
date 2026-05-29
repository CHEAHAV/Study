import os
import random
import io
import qrcode
from telegram import Update, ReplyKeyboardMarkup, KeyboardButton, ReplyKeyboardRemove
from telegram.ext import ContextTypes, ConversationHandler, CommandHandler, MessageHandler, filters
import database

# Define States
NAME, PHONE, OTP = range(3)
ADMIN_ID = int(os.getenv("ADMIN_ID", 0))

def get_main_menu(user_id):
    keyboard = [[KeyboardButton("📋 My Profile")]]
    if user_id == ADMIN_ID:
        keyboard.append([KeyboardButton("👥 Admin Panel")])
    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id # type: ignore
    
    # --- 1. HANDLE QR SCAN (AUTO-LOGIN) ---
    if context.args and context.args[0].startswith("LOGIN_"):
        otp_from_qr = context.args[0].replace("LOGIN_", "")
        
        if database.verify_user_otp(user_id, otp_from_qr):
            user = database.get_user(user_id)
            await update.message.reply_text( # type: ignore
                f"✅ <b>QR Login Successful!</b>\nWelcome back, {user.name}.", # type: ignore
                reply_markup=get_main_menu(user_id),
                parse_mode="HTML"
            )
            return ConversationHandler.END
        else:
            await update.message.reply_text("❌ QR Code invalid or expired. Type /start to get a new one.") # type: ignore
            return ConversationHandler.END

    # --- 2. REGULAR LOGIN/REGISTRATION CHECK ---
    user = database.get_user(user_id)

    if user:
        # Generate OTP and QR Code
        otp_code = str(random.randint(100000, 999999))
        database.set_user_otp(user_id, otp_code)
        
        bot_info = await context.bot.get_me()
        login_link = f"https://t.me/{bot_info.username}?start=LOGIN_{otp_code}"
        
        # Generate QR Code Image
        qr = qrcode.QRCode(box_size=10, border=2)
        qr.add_data(login_link)
        qr.make(fit=True)
        img = qr.make_image(fill_color="black", back_color="white")
        
        bio = io.BytesIO()
        bio.name = 'login_qr.png'
        img.save(bio)
        bio.seek(0)

        await update.message.reply_photo( # type: ignore
            photo=bio,
            caption=(
                f"🔐 <b>Secure QR Login</b>\n\n"
                f"Scan this QR with your phone camera or click the link below to login automatically:\n\n"
                f"🔗 <a href='{login_link}'>Auto-Login Link</a>\n\n"
                f"<i>Or type the code manually:</i> <code>{otp_code}</code>"
            ),
            parse_mode="HTML"
        )
        return OTP

    # --- 3. NEW USER REGISTRATION ---
    payload = context.args[0] if context.args else "Direct"
    context.user_data['source'] = payload # type: ignore
    await update.message.reply_text("👋 Welcome! Please enter your <b>Full Name</b>:", parse_mode="HTML") # type: ignore
    return NAME

async def verify_otp(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id # type: ignore
    user_input = update.message.text # type: ignore
    
    if database.verify_user_otp(user_id, user_input): # type: ignore
        user = database.get_user(user_id)
        await update.message.reply_text( # type: ignore
            f"✅ <b>Login Successful!</b>\nWelcome, {user.name}.", # type: ignore
            parse_mode="HTML",
            reply_markup=get_main_menu(user_id)
        )
        return ConversationHandler.END
    else:
        await update.message.reply_text("❌ Invalid code. Please try again.") # type: ignore
        return OTP

# ... (get_name, get_phone, handle_menu_click, my_info, admin_list remain same) ...

async def get_name(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data['name'] = update.message.text # type: ignore
    btn = [[KeyboardButton("📲 Share Phone Number", request_contact=True)]]
    markup = ReplyKeyboardMarkup(btn, one_time_keyboard=True, resize_keyboard=True)
    await update.message.reply_text(f"Nice to meet you! Now, please share your phone number:", reply_markup=markup) # type: ignore
    return PHONE

async def get_phone(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id # type: ignore
    contact = update.message.contact # type: ignore
    data = {
        "name": context.user_data['name'], # type: ignore
        "phone": contact.phone_number, # type: ignore
        "source": context.user_data.get('source') # type: ignore
    }
    database.save_user(user_id, data)
    await update.message.reply_text("✅ Registration Complete!", reply_markup=get_main_menu(user_id)) # type: ignore
    return ConversationHandler.END

async def handle_menu_click(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text # type: ignore
    if text == "📋 My Profile":
        await my_info(update, context)
    elif text == "👥 Admin Panel":
        await admin_list(update, context)

async def my_info(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = database.get_user(update.effective_user.id) # type: ignore
    if user:
        text = f"📋 <b>Your Data</b>\n<b>Name:</b> {user.name}\n<b>Phone:</b> {user.phone}\n<b>Source:</b> {user.source}"
        await update.message.reply_text(text, parse_mode="HTML") # type: ignore
    else:
        await update.message.reply_text("No data found. Click /start.") # type: ignore

async def admin_list(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != ADMIN_ID: return # type: ignore
    users = database.get_all_users()
    if not users:
        await update.message.reply_text("No users found.") # type: ignore
        return
    msg = "👥 <b>Registered Users:</b>\n"
    for u in users: msg += f"• {u.name} | {u.phone}\n"
    await update.message.reply_text(msg, parse_mode="HTML") # type: ignore

async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Action cancelled.", reply_markup=get_main_menu(update.effective_user.id)) # type: ignore
    return ConversationHandler.END

conv_handler = ConversationHandler(
    entry_points=[CommandHandler("start", start)],
    states={
        NAME: [MessageHandler(filters.TEXT & ~filters.COMMAND, get_name)],
        PHONE: [MessageHandler(filters.CONTACT, get_phone)],
        OTP: [MessageHandler(filters.TEXT & ~filters.COMMAND, verify_otp)],
    },
    fallbacks=[CommandHandler("cancel", cancel)],
)