from pathlib import Path
from dotenv import load_dotenv
load_dotenv()
from flask import Flask, jsonify, request, send_from_directory
from ai import javob_ber, katalog

BASE = Path(__file__).parent
app = Flask(__name__, static_folder=str(BASE / "static"), static_url_path="")

@app.get("/")
def bosh_sahifa():
    return send_from_directory(app.static_folder, "index.html")

@app.get("/api/products")
def mahsulotlar():
    return jsonify(katalog())

@app.post("/api/chat")
def chat():
    tarix = (request.get_json(force=True) or {}).get("history", [])
    return jsonify({"reply": javob_ber(tarix)})

if __name__ == "__main__":
    print("Sayt: http://localhost:5000")
    app.run(port=5000, debug=True)
