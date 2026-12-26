# PDF Summarizer

A Flask web app that extracts text from a PDF and creates a short summary.

## Features

- Upload a PDF and view its extracted text
- Summary of up to 10 key sentences, kept in their original order
- Friendly errors for missing, non-PDF or unreadable files

## How it works

This is extractive summarization, with no external AI model or API key. Each sentence is scored by how often its words appear in the document, and the highest-scoring sentences are selected.

## Tech stack

Python, Flask, PyMuPDF, HTML, CSS, JavaScript

## Run locally

```bash
git clone https://github.com/Dhanu2106/AI-PDF-Summarizer.git
cd AI-PDF-Summarizer
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install flask pymupdf
python app.py
```

Open http://127.0.0.1:5000 in your browser.

## Limitations

- Scanned (image-only) PDFs are not supported, as there is no OCR
- Uploaded files stay in the `uploads/` folder
- The text cleanup is tuned partly for resume-style documents
