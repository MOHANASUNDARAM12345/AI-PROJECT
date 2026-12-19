
import os

from dotenv import load_dotenv
from flask import Flask, render_template, request

from gemini_service import get_answer_with_fallback

load_dotenv()

app = Flask(__name__)


@app.after_request
def security_headers(response):
    response.headers.setdefault("X-Content-Type-Options", "nosniff")
    response.headers.setdefault("X-Frame-Options", "DENY")
    response.headers.setdefault(
        "Content-Security-Policy", "default-src 'self'; style-src 'self'; script-src 'self'"
    )
    response.headers.setdefault("Referrer-Policy", "no-referrer")
    return response

# Home Page
@app.route("/")
def home():
    return render_template("index.html")

# AI Assistant Page
@app.route("/assistant")
def assistant():
    return render_template(
        "assistant.html",
        question="",
        answer=""
    )

# Chatbot Response
@app.errorhandler(404)
def not_found(error):
    return render_template("404.html"), 404


@app.route("/chat", methods=["POST"])
def chat():
    question = request.form.get("question", "").strip()

    if len(question) > 200:
        # Server-side limit (HTML maxlength is client-only).
        answer = ("Your question is too long. Please keep it to 200 "
                  "characters or fewer and try again.")
    elif question:
        answer = get_answer_with_fallback(question)
    else:
        answer = ""

    return render_template(
        "assistant.html",
        question=question,
        answer=answer
    )

# College Information Page
@app.route("/info")
def info():
    return render_template("info.html")

# Features Page
@app.route("/features")
def features():
    return render_template("features.html")

# About Page
@app.route("/about")
def about():
    return render_template("about.html")

# Contact Page
@app.route("/contact")
def contact():
    return render_template("contact.html")

# Run Flask Application (safe defaults: localhost only, debugger off.
# Developers may opt in explicitly via FLASK_HOST / FLASK_DEBUG env vars.)
if __name__ == "__main__":
    app.run(
        host=os.getenv("FLASK_HOST", "127.0.0.1"),
        port=int(os.getenv("FLASK_PORT", "5000")),
        debug=os.getenv("FLASK_DEBUG", "0") == "1",
    )