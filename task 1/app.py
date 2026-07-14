from flask import Flask, render_template, request, jsonify
from googletrans import Translator

app = Flask(__name__)
translator = Translator()

LANGUAGES = {
    "English": "en",    "Hindi": "hi",
    "Spanish": "es",
    "French": "fr",
    "German": "de",
    "Chinese": "zh-cn",
    "Japanese": "ja",
    "Tamil": "ta",
    "Telugu": "te",
    "Arabic" : "ar",
    "Korean" :"ko"
}

@app.route("/")
def home():
    return render_template("index.html", languages=list(LANGUAGES.keys()))

@app.route("/translate", methods=["POST"])
def translate():
    data = request.get_json()
    text = data.get("text", "").strip()
    source_lang = data.get("source_lang")
    target_lang = data.get("target_lang")

    if not text:
        return jsonify({"error": "Please enter text to translate."}), 400

    if source_lang not in LANGUAGES:
        return jsonify({"error": f"Invalid source language: {source_lang}"}), 400

    if target_lang not in LANGUAGES:
        return jsonify({"error": f"Invalid target language: {target_lang}"}), 400

    if source_lang == target_lang:
        return jsonify({"error": "Source and target languages cannot be the same."}), 400

    try:
        src_code = LANGUAGES[source_lang]
        dest_code = LANGUAGES[target_lang]

        print(f"Source: {source_lang} -> {src_code}")
        print(f"Target: {target_lang} -> {dest_code}")
        print(f"Text: {text}")

        result = translator.translate(text, src=src_code, dest=dest_code)

        return jsonify({
            "translated_text": result.text
        })

    except Exception as e:
        print("TRANSLATION ERROR:", e)
        return jsonify({"error": f"Translation failed: {str(e)}"}), 500
        
if __name__ == "__main__":
    app.run(debug=True)