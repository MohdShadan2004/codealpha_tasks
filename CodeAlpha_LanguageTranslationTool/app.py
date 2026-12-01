
from flask import Flask, render_template, request, jsonify
from langdetect import detect, LangDetectException
import requests

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/translate", methods=["POST"])
def translate():

    data = request.get_json()

    text = data.get("text", "").strip()
    source = data.get("source", "auto")
    target = data.get("target", "hi")

    if not text:
        return jsonify({"error": "Please enter some text"}), 400

    try:

        if source == "auto":
            source = detect(text)

        if source == target:
            return jsonify({
                "translated_text": text,
                "detected_language": source
            })

        params = {
            "q": text,
            "langpair": f"{source}|{target}"
        }

        response = requests.get(
            "https://api.mymemory.translated.net/get",
            params=params,
            timeout=15
        )

        response.raise_for_status()
        result = response.json()

        if result.get("responseStatus") != 200:
            return jsonify({"error": "Translation failed"}), 502

        translated_text = result["responseData"]["translatedText"]

        return jsonify({
            "translated_text": translated_text,
            "detected_language": source
        })

    except LangDetectException:
        return jsonify({"error": "Language detection failed"}), 400

    except requests.RequestException:
        return jsonify({"error": "Translation service unavailable"}), 502


if __name__ == "__main__":
    app.run(debug=True)
