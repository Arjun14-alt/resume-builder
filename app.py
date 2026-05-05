from flask import Flask, render_template, request, send_file
import pdfkit
import os

app = Flask(__name__)   # 👈 THIS MUST BE FIRST

WKHTML_PATH = r"C:\Program Files\wkhtmltopdf\bin\wkhtmltopdf.exe"
config = pdfkit.configuration(wkhtmltopdf=WKHTML_PATH)


@app.route("/")
def form():
    return render_template("form.html")


@app.route("/generate", methods=["POST"])
def generate():
    stream = request.form.get("stream", "")

    data = {
        "stream": stream,
        "name": request.form.get("name", ""),
        "email": request.form.get("email", ""),
        "phone": request.form.get("phone", ""),
        "summary": request.form.get("summary", ""),
        "skills": request.form.get("skills", "").split(","),
        "experience": request.form.get("experience", ""),
        "education": request.form.get("education", ""),
        "achievements": request.form.get("achievements", ""),
        "projects": request.form.get("projects", "")
    }

    html = render_template("resume.html", **data)

    os.makedirs("output", exist_ok=True)
    output_path = "output/resume.pdf"

    pdfkit.from_string(html, output_path, configuration=config)

    return send_file(output_path, as_attachment=True)


if __name__ == "__main__":
    app.run(debug=True)