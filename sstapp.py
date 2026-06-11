from flask import Flask, render_template, request, jsonify
import sys

app = Flask(__name__)

import sstracker
sys.path.append(".")
from sstracker import load_student, student, save_student

@app.route("/")
def home():
    students = load_student()
    return render_template("home.html", students=students)

@app.route("/add_student", methods=["GET", "POST"])
def add_student():
    if request.method == "POST":
        data = request.get_json()
        s = student(data["name"], data["age"], data["maths"], data["science"], 0, 0)
        students = load_student()
        students.append(s)
        save_student(students)
        return jsonify({"success": True, "message": f"{data['name']} added successfully!"})
    return render_template("add_student.html")

    
@app.route("/scoring_student", methods=["GET", "POST"])
def scoring_student():
    if request.method == "POST":
        data = request.get_json()
        maths = int(data["maths"])
        science = int(data["science"])
        score = 0
        if maths >= 75: score += 25
        elif maths >= 45: score += 15
        else: score += 5
        if science >= 75: score += 25
        elif science >= 45: score += 15
        else: score += 5
        if score >= 40: message = "Excellent — keep going!"
        elif score >= 25: message = "Little improvement needed."
        else: message = "Work hard — check your study routine."
        return jsonify({"score": score, "message": message})
    return render_template("scoring.html")


@app.route("/add_study_hours", methods=["GET", "POST"])
def add_study_hours():
    if request.method == "POST":
        data = request.get_json()
        name = data["name"]
        subject = data["subject"]
        hours = int(data["hours"])
        students = load_student()
        
        for s in students:
            if s.name.lower() == name.lower():
                s.add_study_hours(subject, hours)
                save_student(students)
                return jsonify({"success":True,"message":f"added{hours}hours to {name}'s{subject}."})
        return jsonify({"success":False,"message":"Student not found"})
                
    return render_template("add_hour.html")

@app.errorhandler(404)
def page_not_found(e):
    return render_template("404.html"),404

if __name__ == "__main__":
    app.run(debug=True)
