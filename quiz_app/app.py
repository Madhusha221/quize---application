from flask import Flask, render_template, request, redirect, url_for, session
from flask_sqlalchemy import SQLAlchemy
import os

app = Flask(__name__)
app.secret_key = "secret123"

# Database setup
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///quiz.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db = SQLAlchemy(app)

# Models
class Quiz(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    questions = db.relationship("Question", backref="quiz", cascade="all, delete-orphan")

class Question(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    quiz_id = db.Column(db.Integer, db.ForeignKey("quiz.id"), nullable=False)
    text = db.Column(db.String(500), nullable=False)
    option1 = db.Column(db.String(200), nullable=False)
    option2 = db.Column(db.String(200), nullable=False)
    option3 = db.Column(db.String(200), nullable=False)
    option4 = db.Column(db.String(200), nullable=False)
    answer = db.Column(db.String(200), nullable=False)

# Home page: list quizzes
@app.route("/")
def index():
    quizzes = Quiz.query.all()
    return render_template("index.html", quizzes=quizzes)

# Take quiz
@app.route("/quiz/<int:quiz_id>", methods=["GET", "POST"])
def take_quiz(quiz_id):
    quiz = Quiz.query.get_or_404(quiz_id)
    if request.method == "POST":
        score = 0
        for q in quiz.questions:
            if request.form.get(str(q.id)) == q.answer:
                score += 1
        return render_template("result.html", quiz=quiz, score=score, total=len(quiz.questions))
    return render_template("take_quiz.html", quiz=quiz)

# Admin login
@app.route("/admin", methods=["GET", "POST"])
def admin_login():
    if request.method == "POST":
        if request.form["password"] == "admin123":
            session["admin"] = True
            return redirect(url_for("admin_dashboard"))
    return render_template("admin_login.html")

# Admin dashboard
@app.route("/admin/dashboard")
def admin_dashboard():
    if not session.get("admin"):
        return redirect(url_for("admin_login"))
    quizzes = Quiz.query.all()
    return render_template("admin.html", quizzes=quizzes)

# Create quiz
@app.route("/admin/create_quiz", methods=["GET", "POST"])
def create_quiz():
    if not session.get("admin"):
        return redirect(url_for("admin_login"))
    if request.method == "POST":
        title = request.form["title"]
        new_quiz = Quiz(title=title)
        db.session.add(new_quiz)
        db.session.commit()
        return redirect(url_for("admin_dashboard"))
    return render_template("create_quiz.html")

# Add question
@app.route("/admin/add_question/<int:quiz_id>", methods=["GET", "POST"])
def add_question(quiz_id):
    if not session.get("admin"):
        return redirect(url_for("admin_login"))
    quiz = Quiz.query.get_or_404(quiz_id)
    if request.method == "POST":
        q = Question(
            quiz_id=quiz_id,
            text=request.form["text"],
            option1=request.form["option1"],
            option2=request.form["option2"],
            option3=request.form["option3"],
            option4=request.form["option4"],
            answer=request.form["answer"],
        )
        db.session.add(q)
        db.session.commit()
        return redirect(url_for("admin_dashboard"))
    return render_template("add_question.html", quiz=quiz)

if __name__ == "__main__":
    app.run(debug=True)
