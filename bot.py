from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

TOKEN = "8133555448:AAHROiEp1a5rPYUYmZCIiV8xcTa6TkI8zBA"
ADMIN_ID = 6994157864   # o'zingizning Telegram user ID’ingiz

# Bu yerda vaqtincha xotirada saqlaymiz (database shart emas)
user_states = {}  # {user_id: "waiting_name"}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    await update.message.reply_text(
        f"Salom {user.first_name}! 😊\nIltimos, ismingizni yozing:"
    )
    user_states[user.id] = "waiting_name"

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    msg = update.message.text

    # Foydalanuvchi ism kiritishi kerak bo'lsa
    if user.id in user_states and user_states[user.id] == "waiting_name":
        full_name = msg

        # 1) Admin’ga yuboramiz
        await context.bot.send_message(
            chat_id=ADMIN_ID,
            text=f"Yangi foydalanuvchi ismi:\n👤 {full_name}\nID: {user.id}"
        )

        # 2) Userga javob qaytaramiz
        await update.message.reply_text("Ismingiz qabul qilindi! ✔️")

        # 3) Foydalanuvchi holatini o‘chirib tashlaymiz
        del user_states[user.id]
        return

    # Agar boshqa xabar bo‘lsa
    await update.message.reply_text("Iltimos, /start bosing.")

async def unknown(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Noma'lum buyruq. /start yozing.")

def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    app.add_handler(MessageHandler(filters.COMMAND, unknown))

    print("Bot ishga tushdi...")
    app.run_polling()

if __name__ == "__main__":
    main()