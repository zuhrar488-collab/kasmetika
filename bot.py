import os, asyncio, logging
from dotenv import load_dotenv
load_dotenv()
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters
from ai import javob_ber, katalog

logging.basicConfig(level=logging.INFO)

def narx(n):
    return f"{n:,}".replace(",", " ") + " so'm"

async def start(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Salom! 💄 Men Lola Beauty maslahatchisiman.\n"
        "Teri turi yoki xohishingizni yozing — mos mahsulot topib beraman.\n"
        "Barcha mahsulotlar: /katalog"
    )

async def katalog_buyrugi(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    matn = "\n\n".join(
        f"{p['emoji']} *{p['nom']}*\n{p['tavsif']}\n{narx(p['narx'])}" for p in katalog()
    )
    await update.message.reply_text(matn, parse_mode="Markdown")

async def xabar(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    tarix = ctx.user_data.setdefault("tarix", [])
    tarix.append({"role": "user", "content": update.message.text})
    await update.message.chat.send_action("typing")
    javob = await asyncio.to_thread(javob_ber, tarix)
    tarix.append({"role": "assistant", "content": javob})
    ctx.user_data["tarix"] = tarix[-12:]
    await update.message.reply_text(javob)

async def main():
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    if not token:
        raise SystemExit(".env fayliga TELEGRAM_BOT_TOKEN ni yozing")
    app = ApplicationBuilder().token(token).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("katalog", katalog_buyrugi))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, xabar))
    await app.initialize()
    await app.start()
    await app.updater.start_polling()
    print("Bot ishga tushdi... (to'xtatish: Ctrl+C)")
    try:
        await asyncio.Event().wait()
    finally:
        await app.updater.stop()
        await app.stop()
        await app.shutdown()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        pass