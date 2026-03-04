from flask import Flask, render_template, request, jsonify, send_file
from chatbot import get_response
from language import detect_language, translate_to_english, translate_back
from voice import speak
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
import os

app = Flask(__name__)

last_reply = ""

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    global last_reply

    data = request.get_json()
    user_input = data.get("message", "")

    lang = detect_language(user_input)
    english_text = translate_to_english(user_input)

    response = get_response(english_text)
    final_text = translate_back(response, lang)

    last_reply = final_text

    # save voice inside static folder
    os.makedirs("static/audio", exist_ok=True)
    voice_path = speak(final_text, lang)

    return jsonify({
        "reply": final_text,
        "voice": voice_path
    })


@app.route("/report")
def report():

    os.makedirs("static/reports", exist_ok=True)

    file_path = "static/reports/report.pdf"

    styles = getSampleStyleSheet()
    doc = SimpleDocTemplate(file_path)

    story = []
    story.append(Paragraph("AI Medical Report", styles["Title"]))
    story.append(Spacer(1, 20))
    story.append(Paragraph(last_reply, styles["Normal"]))

    doc.build(story)

    return send_file(file_path, as_attachment=True)


# Vercel handler
handler = app