import os, json
from pathlib import Path
import httpx

BASE = Path(__file__).parent

# Gemini model nomlari tez-tez o'zgaradi. Agar ishlamasa, AI Studio'dan hozirgi
# nomni ko'rib, .env fayliga GEMINI_MODEL=... deb yozing.
GEMINI_MODELLAR = ["gemini-3.5-flash-lite", "gemini-3.8-flash", "gemini-4-hydrogen"]

def katalog():
    return json.loads((BASE / "products.json").read_text(encoding="utf-8"))

def tizim_matni():
    qatorlar = "\n".join(
        f"- {p['nom']} ({p['turkum']}), {p['narx']} so'm: {p['tavsif']}" for p in katalog()
    )
    return (
        "Sen 'Lola Beauty' kosmetika do'konining maslahatchisisan. "
        "O'zbek tilida, qisqa va samimiy javob ber (foydalanuvchi boshqa tilda yozsa, o'sha tilda). "
        "Faqat quyidagi katalogdagi mahsulotlarni tavsiya qil va narxini ayt. "
        "Tibbiy tashxis qo'yma; teri muammosi jiddiy bo'lsa, shifokorga borishni maslahat ber.\n\n"
        "KATALOG:\n" + qatorlar
    )

def _tozala(tarix):
    xabarlar = tarix[-12:]
    while xabarlar and xabarlar[0]["role"] != "user":
        xabarlar = xabarlar[1:]
    return xabarlar

def _gemini(kalit, xabarlar):
    modellar = ([os.getenv("GEMINI_MODEL")] if os.getenv("GEMINI_MODEL") else []) + GEMINI_MODELLAR
    body = {
        "system_instruction": {"parts": [{"text": tizim_matni()}]},
        "contents": [
            {"role": "user" if x["role"] == "user" else "model", "parts": [{"text": x["content"]}]}
            for x in xabarlar
        ],
        "generationConfig": {"maxOutputTokens": 1000},
    }
    oxirgi = ""
    for model in modellar:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
        try:
            r = httpx.post(url, json=body, headers={"x-goog-api-key": kalit}, timeout=60)
        except Exception as e:
            oxirgi = str(e); continue
        if r.status_code == 200:
            try:
                return r.json()["candidates"][0]["content"]["parts"][0]["text"]
            except Exception:
                oxirgi = "Bo'sh javob keldi"; continue
        oxirgi = f"{model}: {r.status_code} {r.text[:200]}"
    return f"Kechirasiz, AI javob bera olmadi. ({oxirgi})"

def _claude(kalit, xabarlar):
    from anthropic import Anthropic
    r = Anthropic(api_key=kalit).messages.create(
        model=os.getenv("MODEL", "claude-sonnet-5-5"),
        max_tokens=600, system=tizim_matni(), messages=xabarlar,
    )
    return r.content[0].text

def javob_ber(tarix):
    """tarix = [{"role": "user"/"assistant", "content": "..."}]"""
    xabarlar = _tozala(tarix)
    try:
        if os.getenv("GEMINI_API_KEY"):
            return _gemini(os.getenv("GEMINI_API_KEY"), xabarlar)
        if os.getenv("ANTHROPIC_API_KEY"):
            return _claude(os.getenv("ANTHROPIC_API_KEY"), xabarlar)
    except Exception as e:
        return f"Kechirasiz, xatolik yuz berdi: {e}"
    return "AI kaliti sozlanmagan. .env fayliga GEMINI_API_KEY ni yozing."
