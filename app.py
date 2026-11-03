
from flask import Flask, render_template, request, jsonify
import pymupdf
import os
import re
from collections import Counter
from werkzeug.utils import secure_filename

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


# FUNCTION TO GENERATE SUMMARY
def summarize_text(text, sentence_count=10):

    # Remove email addresses
    text = re.sub(r'\S+@\S+', '', text)

    # Remove phone numbers
    text = re.sub(r'\+?\d[\d\s-]{8,}\d', '', text)

    # Remove common document headings
    headings = [
        "professional summary",
        "education",
        "personal projects",
        "technical skills",
        "internship / experience",
        "certification"
    ]

    for heading in headings:
        text = re.sub(
            re.escape(heading),
            '',
            text,
            flags=re.IGNORECASE
        )

    # Split text into sentences
    sentences = re.split(r'(?<=[.!?])\s+', text)

    sentences = [
        sentence.strip()
        for sentence in sentences
        if len(sentence.strip().split()) > 5
    ]

    if not sentences:
        return "Not enough text to generate a summary."

    # Remove common words
    stop_words = {
        "the", "is", "are", "was", "were",
        "a", "an", "and", "or", "in", "on",
        "to", "of", "for", "with", "this",
        "that", "it", "as", "by", "from"
    }

    words = re.findall(r'\b[a-zA-Z]+\b', text.lower())

    word_frequency = Counter(
        word for word in words
        if word not in stop_words
    )

    # Calculate sentence scores
    scores = {}

    for sentence in sentences:

        sentence_words = re.findall(
            r'\b[a-zA-Z]+\b',
            sentence.lower()
        )

        scores[sentence] = sum(
            word_frequency[word]
            for word in sentence_words
        ) / max(len(sentence_words), 1)

    # Select important sentences
    important_sentences = sorted(
        sentences,
        key=lambda sentence: scores[sentence],
        reverse=True
    )[:sentence_count]

    # Preserve original sentence order
    summary = [
        sentence for sentence in sentences
        if sentence in important_sentences
    ]

    return " ".join(summary)


# HOME PAGE
@app.route("/")
def home():
    return render_template("index.html")


# PDF UPLOAD AND SUMMARIZATION
@app.route("/upload", methods=["POST"])
def upload_pdf():

    if "pdf" not in request.files:
        return jsonify({"error": "No PDF selected"}), 400

    file = request.files["pdf"]

    if file.filename == "":
        return jsonify({"error": "Please select a PDF"}), 400

    if not file.filename.lower().endswith(".pdf"):
        return jsonify({"error": "Only PDF files are allowed"}), 400

    filename = secure_filename(file.filename)

    file_path = os.path.join(UPLOAD_FOLDER, filename)

    try:
        file.save(file_path)

        # Extract PDF text
        document = pymupdf.open(file_path)

        text = ""

        for page in document:
            text += page.get_text() + "\n"

        document.close()

        if not text.strip():
            return jsonify({
                "error": "No readable text found in this PDF."
            }), 400

        # Generate summary
        summary = summarize_text(text, sentence_count=10)

        return jsonify({
            "message": "PDF summarized successfully!",
            "text": text,
            "summary": summary
        })

    except Exception as e:

        print("PDF Error:", str(e))

        return jsonify({
            "error": "Unable to process PDF. Check the terminal."
        }), 500


# RUN FLASK APPLICATION
if __name__ == "__main__":
    app.run(debug=True)
