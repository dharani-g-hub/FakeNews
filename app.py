from flask import Flask, request, jsonify, render_template
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

def check_fake(text):
    lower = text.lower()
    score = 0

    # 1. URGENT
    if "urgent" in lower:
        score += 2
    # 2. SHOCKING
    if "shocking" in lower:
        score += 2
    # 3. SECRET
    if "secret" in lower:
        score += 2
    # 4. FREE
    if "free" in lower:
        score += 2
    # 5. CLICK LINK / CLICK HERE
    if "click link" in lower or "click here" in lower or "click" in lower:
        score += 2
    # 6. SHARE FAST / SHARE
    if "share fast" in lower or "share" in lower or "forward" in lower:
        score += 2
    # 7. !!! 
    if "!!!" in text or "!!" in text or text.count("!") >= 2:
        score += 2
    if any(word in text.lower() for word in ["free-gift", "free gift", "example.com", "winner", "prize", "claim now"]):
        score += 3
    if score >= 2:
        confidence = min(95, 70 + score * 3)
        return "FAKE", confidence
    else:
        return "REAL", 88

@app.route("/check", methods=["POST"])
@app.route("/predict", methods=["POST"])
def check():
    data = request.get_json()
    text = data.get("text", "") + " " + data.get("url", "") + " " + data.get("link", "")
    result, conf = check_fake(text)
    return jsonify({"result": result, "confidence": conf})

@app.route("/")
def home():
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)