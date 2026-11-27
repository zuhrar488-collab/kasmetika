// Telegram bot nomini shu yerga yozing (@ belgisiz), masalan: "lola_beauty_bot"
const BOT_USERNAME = "lola_beauty_uz_bot";

const $ = id => document.getElementById(id);
const som = n => n.toLocaleString("ru-RU") + " so'm";
let products = [], tarix = [];

if (BOT_USERNAME) $("botLink").href = "https://t.me/" + BOT_USERNAME;

fetch("/api/products").then(r => r.json()).then(d => {
  products = d;
  $("shades").innerHTML = d.map((p, i) => `<i style="background:${p.rang};animation-delay:${i * 80}ms"></i>`).join("");
  const turkumlar = ["Hammasi", ...new Set(d.map(p => p.turkum))];
  $("chips").innerHTML = turkumlar.map((t, i) => `<button class="chip" aria-pressed="${i === 0}" data-t="${t}">${t}</button>`).join("");
  chiz("Hammasi");
});

function chiz(t) {
  const list = t === "Hammasi" ? products : products.filter(p => p.turkum === t);
  $("grid").innerHTML = list.map(p => `
    <article class="card">
      <div class="tile" style="background:linear-gradient(160deg,${p.rang},${p.rang}cc)"><span>${p.emoji}</span></div>
      <h3>${p.nom}</h3><p>${p.tavsif}</p>
      <div class="row"><span class="price">${som(p.narx)}</span>
      <button class="ask" data-n="${p.nom}">AI'dan so'rash</button></div>
    </article>`).join("");
}

$("chips").addEventListener("click", e => {
  const b = e.target.closest(".chip"); if (!b) return;
  document.querySelectorAll(".chip").forEach(c => c.setAttribute("aria-pressed", c === b));
  chiz(b.dataset.t);
});
$("grid").addEventListener("click", e => {
  const b = e.target.closest(".ask"); if (!b) return;
  ochish(); yubor(`"${b.dataset.n}" haqida batafsil ayting. Kimga mos?`);
});

function ochish() { $("chat").hidden = false; $("fab").hidden = true; $("inp").focus(); }
$("fab").onclick = ochish;
$("askHero").onclick = ochish;
$("close").onclick = () => { $("chat").hidden = true; $("fab").hidden = false; };

function qosh(matn, kim) {
  const d = document.createElement("div");
  d.className = "m " + kim; d.textContent = matn;
  $("msgs").appendChild(d); $("msgs").scrollTop = 1e9; return d;
}

async function yubor(matn) {
  qosh(matn, "me"); tarix.push({ role: "user", content: matn });
  const kut = qosh("Yozmoqda...", "bot");
  try {
    const r = await fetch("/api/chat", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ history: tarix }) });
    const { reply } = await r.json();
    kut.textContent = reply; tarix.push({ role: "assistant", content: reply });
  } catch { kut.textContent = "Server bilan aloqa yo'q. app.py ishlayaptimi?"; tarix.pop(); }
}

function jonat() { const v = $("inp").value.trim(); if (!v) return; $("inp").value = ""; yubor(v); }
$("go").onclick = jonat;
$("inp").addEventListener("keydown", e => { if (e.key === "Enter") jonat(); });
