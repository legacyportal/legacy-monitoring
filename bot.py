import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Legacy Monitoring Bot is online! Use /add <Instagram URL>"
    )

async def add(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text(
            "Use: /add https://www.instagram.com/username/"
        )
        return

    url = context.args[0]

    await update.message.reply_text(
        f"Profile received: {url}\nMonitoring setup pending."
    )

def main():
    if not TOKEN:
        raise RuntimeError("TELEGRAM_BOT_TOKEN is missing!")

    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("add", add))
    print("Legacy Monitoring Bot is starting...")
    app.run_polling()

if __name__ == "__main__":
    main()
