import json
from jinja2 import Environment, FileSystemLoader
import os

class ResumeBuilder:
    def __init__(self, template_name="basic.html"):
        self.env = Environment(loader=FileSystemLoader("templates"))
        self.template = self.env.get_template(template_name)

    def load_data(self, path):
        with open(path, "r") as f:
            return json.load(f)

    def render_resume(self, data):
        return self.template.render(data)

    def save_html(self, html, filename="output/resume.html"):
        os.makedirs("output", exist_ok=True)
        with open(filename, "w", encoding="utf-8") as f:
            f.write(html)