# Lola Beauty — kosmetika sayti + Telegram bot + AI

## Papka tarkibi
- `app.py` — sayt serveri (Flask)
- `bot.py` — Telegram bot
- `ai.py` — ikkalasi ishlatadigan AI maslahatchi
- `products.json` — mahsulotlar ro'yxati (shu yerga yangi mahsulot qo'shasiz)
- `static/` — saytning ko'rinishi (index.html, style.css, script.js)

## 1-qadam: o'rnatish (bir marta)
1. Papkani Visual Studio'da oching (File → Open → Folder).
2. `setup.bat` faylini ikki marta bosing. U kerakli kutubxonalarni o'rnatadi va `.env` faylini yaratadi.

## 2-qadam: kalitlar
- **Telegram token:** Telegramda `@BotFather` → `/newbot` → bot nomini bering → token oling.
- **AI kaliti:** console.anthropic.com → API Keys → yangi kalit yarating.
- `.env` faylini oching va ikkala qiymatni yozing.

## 3-qadam: ishga tushirish
- Sayt: `start_site.bat` → brauzerda http://localhost:5000
- Bot: `start_bot.bat` → Telegramda botingizga `/start` yozing
(Ikkalasi alohida oynada ishlaydi.)

## Moslash
- Mahsulotlar: `products.json`
- Do'kon nomi: `index.html` va `ai.py` ichida "Lola Beauty" ni almashtiring
- Bot havolasi: `static/script.js` boshidagi `BOT_USERNAME` ga bot nomini yozing
- Ranglar: `style.css` boshidagi `:root` qismi
