import os
import tempfile
from flask import Flask, request, send_file, render_template_string
from scraper import fetch_and_convert_to_pdf

app = Flask(__name__)

TEMPLATE = """
<!DOCTYPE html>
<html lang="uz">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Claude Chat → PDF</title>
    <style>
        body { font-family: system-ui; max-width: 600px; margin: 80px auto; padding: 0 20px; }
        input[type=url] { width: 100%; padding: 12px; font-size: 16px; border: 1px solid #ccc; border-radius: 6px; }
        button { margin-top: 12px; padding: 12px 24px; background: #d97706; color: white; border: none; border-radius: 6px; font-size: 16px; cursor: pointer; }
        button:hover { background: #b45309; }
        .error { color: red; margin-top: 12px; }
    </style>
</head>
<body>
    <h1>Claude Chat → PDF</h1>
    <p>Claude share linkini kiriting, PDF fayl yuklab olasiz.</p>
    <form method="POST" action="/convert">
        <input type="url" name="url" placeholder="https://claude.ai/share/..." required>
        <button type="submit">PDF qilib yuklash</button>
    </form>
    {% if error %}<p class="error">{{ error }}</p>{% endif %}
</body>
</html>
"""


@app.route("/")
def index():
    return render_template_string(TEMPLATE)


@app.route("/convert", methods=["POST"])
def convert():
    url = request.form.get("url", "").strip()
    if not url or "claude.ai/share" not in url:
        return render_template_string(TEMPLATE, error="Iltimos, to'g'ri Claude share linkini kiriting.")

    try:
        pdf_path = fetch_and_convert_to_pdf(url)
        return send_file(pdf_path, as_attachment=True, download_name="claude_chat.pdf", mimetype="application/pdf")
    except Exception as e:
        return render_template_string(TEMPLATE, error=f"Xatolik: {e}")


if __name__ == "__main__":
    app.run(debug=True, port=5000)
