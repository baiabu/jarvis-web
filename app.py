from flask import Flask, request, jsonify, render_template_string

app = Flask(__name__)

PAGE = """
<!doctype html>
<html lang="ru">
<head><meta charset="utf-8"><title>Джарвис</title></head>
<body style="font-family:sans-serif;text-align:center;margin-top:80px">
  <h1>Джарвис</h1>
  <button id="mic" style="font-size:24px;padding:20px">🎤 Говорить</button>
  <p id="you"></p>
  <p id="bot"></p>
<script>
const R = window.SpeechRecognition || window.webkitSpeechRecognition;
const rec = new R();
rec.lang = "ru-RU";
rec.onerror = (e) => { document.getElementById("bot").textContent = "Ошибка: " + e.error; };
rec.onend = () => { if (!document.getElementById("you").textContent) document.getElementById("bot").textContent = "Ничего не услышал"; };
document.getElementById("mic").onclick = () => rec.start();
rec.onresult = async (e) => {
  const text = e.results[0][0].transcript;
  document.getElementById("you").textContent = "Вы: " + text;
  const r = await fetch("/ask", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({text})
  });
  const data = await r.json();
  document.getElementById("bot").textContent = "Джарвис: " + data.answer;
  const u = new SpeechSynthesisUtterance(data.answer);
  u.lang = "ru-RU";
  speechSynthesis.speak(u);
};
</script>
</body>
</html>
"""

@app.route("/")
def index():
    return render_template_string(PAGE)

import time

@app.route("/ask", methods=["POST"])
def ask():
    text = request.json["text"].lower()
    if "привет" in text:
        answer = "Привет, Абу"
    elif "время" in text:
        answer = time.strftime("Сейчас %H часов %M минут")
    else:
        answer = "Вы сказали: " + text
    return jsonify(answer=answer)

if __name__ == "__main__":
    app.run(debug=True)