from flask import Flask, request, render_template_string
import os

app = Flask(__name__)


def load_index_html() -> str:
    """
    Load the existing index.html from this folder so
    the form markup stays exactly the same.
    """
    base_dir = os.path.dirname(os.path.abspath(__file__))
    index_path = os.path.join(base_dir, "index.html")
    with open(index_path, "r", encoding="utf-8") as f:
        return f.read()


INDEX_HTML = load_index_html()


@app.route("/", methods=["GET"])
def home():
    # Serve the original HTML page
    return INDEX_HTML


@app.route("/contact", methods=["POST"])
def contact():
    # Mimic ContactServlet.doPost behavior
    name = request.form.get("name", "")
    return render_template_string(
        "<h2>Thank You!</h2>"
        "<p>Your query has been submitted successfully, {{ name }}.</p>",
        name=name,
    )


if __name__ == "__main__":
    # Run similar to student_registration (port 8081 to avoid conflict)
    app.run(host="127.0.0.1", port=8081, debug=True)

