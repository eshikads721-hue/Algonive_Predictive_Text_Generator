from flask import Flask, render_template, request, jsonify
from predictor import PredictiveTextGenerator

app = Flask(__name__)

# Load prediction model
predictor = PredictiveTextGenerator("train.txt")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()

    sentence = data.get("sentence", "").strip()

    suggestions = predictor.predict_next_word(sentence)

    return jsonify({
        "suggestions": suggestions
    })


@app.route("/add_word", methods=["POST"])
def add_word():
    data = request.get_json()

    sentence = data.get("sentence", "").strip()

    predictor.add_sentence(sentence)

    return jsonify({
        "message": "Sentence Added Successfully"
    })


if __name__ == "__main__":
    app.run(debug=True)