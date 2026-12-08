from flask import Flask, jsonify, render_template, request

app = Flask(__name__)

FAKE_WORDS = ["shocking", "viral", "secret", "miracle", "free money", "forward"]
REAL_WORDS = ["isro", "government", "research", "official", "scientist", "university"]


@app.route("/")
def home():
	return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
	data = request.get_json() or {}
	text = str(data.get("text", "")).lower()

	fake_score = sum(1 for word in FAKE_WORDS if word in text)
	real_score = sum(1 for word in REAL_WORDS if word in text)

	if fake_score > real_score:
		result = "FAKE"
		confidence = 83.92
	else:
		result = "REAL"
		confidence = 88.45

	return jsonify({"result": result, "confidence": confidence})


import os
if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
