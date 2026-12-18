from flask import Flask, request, redirect, render_template, session, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import check_password_hash
from functools import wraps
import os
app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///students.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not session.get("logged_in"):
            return redirect(url_for("login"))
        return f(*args, **kwargs)
    return decorated_function
app.secret_key = os.environ.get("SECRET_KEY")
if not app.secret_key:
    raise RuntimeError("SECRET_KEY environment variable is required")
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = os.environ.get("ADMIN_USERNAME")
        password_hash = os.environ.get("ADMIN_PASSWORD_HASH")

        if (
            request.form.get("username") == username
            and password_hash
            and check_password_hash(
                password_hash,
                request.form.get("password", "")
            )
        ):
            session.clear()
            session["logged_in"] = True
            return redirect(url_for("home"))

        flash("Invalid username or password", "error")

    return render_template("login.html")
class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    course = db.Column(db.String(100), nullable=False)


with app.app_context():
    db.create_all()


@app.route("/")
@login_required
def home():
    students = Student.query.all()
    return render_template("index.html", students=students)


@app.route("/add", methods=["POST"])
@login_required
def add_student():
    student = Student(
        name=request.form["name"],
        email=request.form["email"],
        course=request.form["course"]
    )
    db.session.add(student)
    db.session.commit()
    return redirect("/")


@app.route("/delete/<int:id>", methods=["POST"])
@login_required
def delete_student(id):
    student = Student.query.get_or_404(id)
    db.session.delete(student)
    db.session.commit()
    return redirect("/")


@app.route("/edit/<int:id>")
@login_required
def edit_student(id):
    student = Student.query.get_or_404(id)
    return render_template("edit.html", student=student)


@app.route("/update/<int:id>", methods=["POST"])
@login_required
def update_student(id):
    student = Student.query.get_or_404(id)

    student.name = request.form["name"]
    student.email = request.form["email"]
    student.course = request.form["course"]

    db.session.commit()

    return redirect("/")
@app.route("/logout", methods=["POST"])
def logout():
    session.clear()
    return redirect(url_for("login"))
@app.route("/health")
def health():
    return {"status": "healthy"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
