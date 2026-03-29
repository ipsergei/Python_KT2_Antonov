from pathlib import Path
from flask import Flask, render_template, request
from .. import use_cases

app = Flask(__name__)

@app.get('/')
def index():
    return render_template("index.html")

@app.get("/stats")
def stats():
    return render_template("stats.html")

@app.post("/stats")
def stats_process():
    text_file = request.files.get("text")

    if not text_file:
        return render_template("stats.html", error="Файл не выбран")

    if not text_file.filename.endswith(".txt"):
        return render_template("stats.html", error="Файл должен быть формата .txt")

    try:
        text = text_file.read().decode("utf-8")
        result = use_cases.stats(text, False)

        return render_template("stats_result.html", symbols=result["symbols"], tokens=result["tokens"])

    except Exception:
        return render_template("stats.html", error="Ошибка, не удалось обработать файл")

@app.get("/top")
def top_words():
    return render_template("topwords.html")
@app.post("/top")
def topwords_process():
    text_file = request.files.get("text")

    if not text_file:
        return render_template("topwords.html", error="Файл не выбран")

    if not text_file.filename.endswith(".txt"):
        return render_template("topwords.html", error="Файл должен быть формата .txt")

    try:
        text = text_file.read()

        if len(text) > 1024 * 1024:
            return render_template("topwords.html", error="Файл слишком большой")

        text = text.decode("utf-8")
        result = use_cases.top_words(text)

        return render_template("topwords_result.html", result=result)

    except Exception:
        return render_template("topwords.html", error="Ошибка, не удалось обработать файл")