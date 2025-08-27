from telegram import Update
from telegram.ext import Application, CommandHandler

TOKEN = "8278087886:AAEjFOAX1Ee1VskHUQypG..."

async def start(update: Update, context):
    await update.message.reply_text("✅ Hello! Bot is working")

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.run_polling()

if __name__ == "__main__":
    main()
