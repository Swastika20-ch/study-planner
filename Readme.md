# 📘 Students Study Planner — Smart Task & Progress Tracker

> A web-based study planner built using Flask that helps students generate structured study schedules, track progress, and manage subject-wise tasks efficiently.

![Python](https://img.shields.io/badge/Python-3.x-blue?style=flat-square&logo=python)
![Flask](https://img.shields.io/badge/Flask-Framework-black?style=flat-square&logo=flask)
![SQLite](https://img.shields.io/badge/Database-SQLite-green?style=flat-square)
![License](https://img.shields.io/badge/License-Educational-purple?style=flat-square)

---
## 🚀 Features

- 🔐 User Authentication (Login & Registration)
- 📅 Automated Study Plan Generation
- 📚 Subject-wise Task Distribution
- 🗓️ Day-wise Task Scheduling
- ✅ Mark Tasks as Completed
- 📊 Progress Tracking (Percentage-based)
- 🔄 Adjust Plan (Reschedule incomplete tasks)
- ♻️ Reset Study Plan
- 📈 Daily Study Progress Summary

---

## 🧠 How It Works

```

User Input (Subjects, Days, Hours)
↓
Study Plan Generator
↓
Database Storage (SQLite)
↓
Task Display on Dashboard
↓
Progress Tracking & Updates

```

---

## 📁 Project Structure

```

study_planner/
├── app.py              # Flask backend (routes & logic)
├── planner.py          # Study plan generation logic
├── db.py               # Database connection & schema
├── README.md
├── templates/
│   ├── login.html
│   ├── register.html
│   └── dashboard.html
└── static/
└── style.css

````

---

## ⚙️ Setup & Run

### Step 1: Install dependencies

```bash
pip install flask
````

### Step 2: Run the application

```bash
python app.py
```

### Step 3: Open in browser

```
http://127.0.0.1:5000/
```

---

## 📊 System Functionality

1. User registers and logs into the system
2. Inputs subjects, number of days, and study hours
3. System generates a structured study plan
4. Tasks are stored in SQLite database
5. User marks tasks as completed
6. Progress updates automatically
7. User can adjust or reset the plan

---

## 🗄️ Database Design

### Users Table

| Field    | Description   |
| -------- | ------------- |
| id       | Primary Key   |
| username | User login    |
| password | User password |

### Tasks Table

| Field   | Description       |
| ------- | ----------------- |
| id      | Primary Key       |
| user_id | Linked user       |
| task    | Day-wise label    |
| subject | Subject name      |
| done    | Completion status |
| date    | Assigned date     |

---

## 🛠️ Tech Stack

| Layer    | Technology    |
| -------- | ------------- |
| Backend  | Python, Flask |
| Frontend | HTML, CSS     |
| Database | SQLite        |

---

## 🎯 Advantages

* Simple and user-friendly interface
* Helps in effective time management
* Provides structured study planning
* Tracks daily and subject-wise progress

---

## ⚠️ Limitations

* Basic UI design
* No notification system
* Limited scalability

---

## 🔮 Future Improvements

* 📊 Graph-based progress visualization
* 🤖 AI-based smart scheduling
* 📱 Mobile responsive design
* ⏰ Reminder and notification system

---

## 📄 License

This project is created for educational purposes.
---

