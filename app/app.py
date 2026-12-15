from flask import Flask, request, redirect, render_template
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///students.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)


class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    course = db.Column(db.String(100), nullable=False)


with app.app_context():
    db.create_all()


@app.route("/")
def home():
    students = Student.query.all()
    return render_template("index.html", students=students)


@app.route("/add", methods=["POST"])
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
def delete_student(id):
    student = Student.query.get_or_404(id)
    db.session.delete(student)
    db.session.commit()
    return redirect("/")


@app.route("/edit/<int:id>")
def edit_student(id):
    student = Student.query.get_or_404(id)
    return render_template("edit.html", student=student)


@app.route("/update/<int:id>", methods=["POST"])
def update_student(id):
    student = Student.query.get_or_404(id)

    student.name = request.form["name"]
    student.email = request.form["email"]
    student.course = request.form["course"]

    db.session.commit()

    return redirect("/")
@app.route("/health")
def health():
    return {"status": "healthy"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
