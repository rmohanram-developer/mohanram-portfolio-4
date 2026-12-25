import os
from flask import Flask, render_template, request, flash, redirect, url_for, send_from_directory
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import text


app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "change-this-before-deployment")

database_url = os.environ.get("DATABASE_URL", "sqlite:///portfolio.db")
# Render/Neon may provide postgres://; SQLAlchemy expects postgresql://
if database_url.startswith("postgres://"):
    database_url = database_url.replace("postgres://", "postgresql://", 1)
# Use psycopg 3 driver for PostgreSQL URLs
if database_url.startswith("postgresql://") and "+psycopg" not in database_url:
    database_url = database_url.replace("postgresql://", "postgresql+psycopg://", 1)

app.config["SQLALCHEMY_DATABASE_URI"] = database_url
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db = SQLAlchemy(app)

class ContactMessage(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(180), nullable=False)
    subject = db.Column(db.String(180), nullable=False)
    message = db.Column(db.Text, nullable=False)

with app.app_context():
    db.create_all()

@app.route("/", methods=["GET"])
def home():
    return render_template("index.html")

@app.route("/contact", methods=["POST"])
def contact():
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    subject = request.form.get("subject", "").strip()
    message = request.form.get("message", "").strip()

    if not all([name, email, subject, message]):
        flash("Please complete every field before sending.", "error")
        return redirect(url_for("home") + "#contact")

    try:
        db.session.add(ContactMessage(name=name, email=email, subject=subject, message=message))
        db.session.commit()
        flash("Thank you! Your message has been received.", "success")
    except Exception:
        db.session.rollback()
        app.logger.exception("Could not save contact message")
        flash("Sorry, your message could not be saved. Please email me directly.", "error")
    return redirect(url_for("home") + "#contact")

@app.route("/resume")
def resume():
    resume_path = os.path.join(app.root_path, "static", "resume")
    filename = "Mohanram_R_Resume.pdf"
    if not os.path.isfile(os.path.join(resume_path, filename)):
        return ("Resume PDF has not been added yet. Please add "
                "Mohanram_R_Resume.pdf to static/resume before deployment.", 404)
    return send_from_directory(resume_path, filename, as_attachment=True)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=True)
