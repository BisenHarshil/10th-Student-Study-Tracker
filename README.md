# 📚 Study Tracker

> Track student marks and study hours — built in a single hackathon simulation session.

[![Python](https://img.shields.io/badge/Python-3.13-blue)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-3.1-green)](https://flask.palletsprojects.com)

---

## 📌 What is this?

A Flask web application for tracking student academic performance. Add students, log their daily study hours per subject, check their performance score and view everything on a clean dashboard.

Built independently in a single session simulating a real hackathon — no step-by-step guidance, only bug help when genuinely stuck.

---

## ✨ Features

- ➕ Add students with name, age, maths and science marks
- ⏱️ Log daily study hours per subject per student
- 📊 Calculate performance score based on marks
- 📋 Dashboard table showing all students and their data
- 💾 JSON persistence — data saved across sessions
- ⚠️ Custom 404 error page

---

## 📊 Scoring System

| Marks | Points (per subject) |
|---|---|
| 75 and above | 25 points |
| 45 to 74 | 15 points |
| Below 45 | 5 points |
| **Max total** | **50 points** |

| Score | Message |
|---|---|
| 40+ | Excellent — keep going! |
| 25–39 | Little improvement needed |
| Below 25 | Work hard — check your study routine |

---

## 🛠️ Tech Stack

- **Python 3.13**
- **Flask** — web framework
- **JSON** — data persistence
- **HTML & CSS** — frontend templates
- **Git & GitHub** — version control

---

## 🚀 How to Run

**Step 1 — Clone the repo**
```bash
git clone https://github.com/BisenHarshil/Study-Tracker.git
cd Study-Tracker
```

**Step 2 — Install Flask**
```bash
pip install flask
```

**Step 3 — Run the app**
```bash
python app.py
```

**Step 4 — Open in browser**
```
http://127.0.0.1:5000
```

---

## 📁 Project Structure

```
Study-Tracker/
├── app.py            — Flask routes and application logic
├── sstracker.py      — Student class, save and load functions
├── student.json      — Saved student data
└── templates/
    ├── home.html         — Dashboard with student table
    ├── add_student.html  — Add new student form
    ├── scoring.html      — Check student score
    ├── add_hours.html    — Log study hours
    └── 404.html          — Custom error page
```

---

## 🧠 What this project demonstrates

- Building from a blank file using the 5-question planning method
- Full OOP — Student class with add_study_hours() method
- Flask routing — GET and POST for all pages
- JSON save/load with all attributes including study hours
- Independent debugging — fixed score logic, missing dict fields, attribute mismatches

---

## 👨‍💻 Built By

**Harshil Bisen**
Class 10 · PM Shri Kendriya Vidyalaya
Built as a mock hackathon project — independently, under time pressure, from scratch.

---

*Third project in a series built during 21-day hackathon preparation.*
