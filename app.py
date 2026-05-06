from flask import Flask, render_template, request, send_file
from weasyprint import HTML
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)

# Absolute upload folder (IMPORTANT)
UPLOAD_FOLDER = os.path.join(os.getcwd(), "static", "uploads")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/")
def home():
    return render_template("form.html")


@app.route("/generate", methods=["POST"])
def generate():
    try:
        # ---- PHOTO UPLOAD ----
        photo = request.files.get("photo")
        photo_path = None

        if photo and photo.filename != "":
            filename = secure_filename(photo.filename)
            photo_path = os.path.join(UPLOAD_FOLDER, filename)
            photo.save(photo_path)

        # ---- FORM DATA ----
        data = {
            "name": request.form.get("name", ""),
            "email": request.form.get("email", ""),
            "phone": request.form.get("phone", ""),
            "summary": request.form.get("summary", ""),
            "skills": [s.strip() for s in request.form.get("skills", "").split(",") if s.strip()],
            "experience": request.form.get("experience", ""),
            "education": request.form.get("education", ""),
            "projects": request.form.get("projects", ""),
            "achievements": request.form.get("achievements", ""),
            "stream": request.form.get("stream", ""),
            "photo": photo_path
        }

        html = render_template("resume.html", **data)

        # ---- PDF GENERATION ----
        os.makedirs("output", exist_ok=True)
        output_path = "output/resume.pdf"

        HTML(string=html, base_url=os.getcwd()).write_pdf(output_path)

        return send_file(output_path, as_attachment=True)

    except Exception as e:
        return f"Error generating resume: {str(e)}"