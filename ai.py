import os, json
from pathlib import Path
from anthropic import Anthropic

BASE = Path(__file__).parent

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

def javob_ber(tarix):
    """tarix = [{"role": "user"/"assistant", "content": "..."}]"""
    kalit = os.getenv("ANTHROPIC_API_KEY")
    if not kalit:
        return "AI kaliti sozlanmagan. .env fayliga ANTHROPIC_API_KEY ni yozing."
    xabarlar = tarix[-12:]
    while xabarlar and xabarlar[0]["role"] != "user":
        xabarlar = xabarlar[1:]
    try:
        r = Anthropic(api_key=kalit).messages.create(
            model=os.getenv("MODEL", "claude-sonnet-5-5"),
            max_tokens=600,
            system=tizim_matni(),
            messages=xabarlar,
        )
        return r.content[0].text
    except Exception as e:
        return f"Kechirasiz, xatolik yuz berdi: {e}"
