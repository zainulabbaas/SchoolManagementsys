# 🏫 School Management System

A Python application for managing **student and teacher records**: registration, grades, searching and viewing records. It is built with **object-oriented programming** and stores data in a **JSON file**. The project comes in two versions:

- 🌐 **Web app** (`app.py`), built with **Streamlit**
- 💻 **Command-line app** (`main.py`), which runs in the terminal

---

## ✨ Features

- 👨‍🎓 **Register students** with name, age, email and roll number
- 👩‍🏫 **Register teachers** with name, age, email, subject and teacher ID
- 📝 **Add grades** for any subject (marks from 0 to 100)
- 🔍 **Search a student** by roll number and see their grades and **average marks** (calculated automatically)
- 🔍 **Search a teacher** by teacher ID
- 📋 **View all students and teachers** in interactive tables
- ✅ **Input validation:** email format check, required fields, no duplicate roll numbers or teacher IDs, and marks limited to 0–100
- 💾 **Data is saved** to a JSON file after every change, so records are kept between sessions
- 📊 **Live counts** of students and teachers in the sidebar

## 🛠️ Tech Stack

| Area | Technology |
|---|---|
| Language | Python 3 |
| Web interface | Streamlit |
| Data storage | JSON file |
| Concepts | OOP (abstraction, inheritance, static methods), file handling, data validation |

## 🧱 OOP Design

```
              Persons  (abstract base class)
              ├── get_roles()       – abstract method
              └── validate_email()  – static method shared by all
                    │
        ┌───────────┴───────────┐
     Students                 Teacher
     ├── register()           ├── register()
     ├── find()               ├── find()
     └── add_grade()          └── get_roles()
```

- **Abstraction:** `Persons` uses Python's `ABC` and `@abstractmethod`, so every type of person must define its own role.
- **Inheritance:** `Students` and `Teacher` both inherit shared behaviour, such as email validation, from `Persons`.
- **Separation of concerns:** the web app keeps the **data layer** (load and save), the **classes** (business logic) and the **interface** (Streamlit) separate. The same classes could be used with a different interface.

## 🚀 How to Run

### 1. Clone the repository
```bash
git clone https://github.com/<zainulabbaas>/<SchoolManagementsys>.git
cd <SchoolManagementsys>
```

### 2. Install the requirements
```bash
pip install -r requirements.txt
```

### 3a. Run the web app (Streamlit)
```bash
streamlit run app.py
```
The app opens in your browser at `http://localhost:8501`.

### 3b. Or run the command-line version
```bash
python main.py
```
The menu repeats after each action until you choose Exit:
```
===== School Management System =====
Press 1 to register a Student
Press 2 to register a Teacher
Press 3 to add Grades
Press 4 to show a Students details
Press 5 to show a Teacher details
Press 6 to Exit
```

> 💡 The data file `School_data.json` is created automatically the first time you add a record, so you don't need to set anything up.

## 📸 Screenshots

<!-- Run the app, take screenshots and save them in a folder named "screenshots", then uncomment the lines below -->
<!-- ![Register Student](screenshots/register_student.png) -->
<!-- ![Student Details](screenshots/student_details.png) -->

## 📁 Project Structure

```
├── app.py              # Streamlit web application
├── main.py             # Command-line version
├── requirements.txt    # Python dependencies
├── .gitignore          # Files Git should not upload (e.g. the local database)
└── README.md           # Project documentation
```

## 🗂️ Data Format

Records are stored in `School_data.json` like this:

```json
{
    "Students": [
        {
            "name": "Asha Verma",
            "age": 16,
            "email": "asha@example.com",
            "roll_no": "S001",
            "grades": { "Maths": 88.0, "Science": 92.5 }
        }
    ],
    "Teachers": [
        {
            "name": "Rohit Mehra",
            "age": 35,
            "email": "rohit@example.com",
            "subject": "Maths",
            "teacher_id": 101
        }
    ]
}
```

## 🔮 Future Improvements

- Replace the JSON file with a database (SQLite or MySQL)
- Add update and delete options for students and teachers
- Add login for admins and teachers
- Generate report cards and grade charts
- Deploy the app online with Streamlit Community Cloud

## 👤 Author

**Zainul Abbas**
B.Tech Computer Science & Engineering, AKTU Lucknow
- GitHub: (https://github.com/zainulabbaas)
- LinkedIn: (https://linkedin.com/in/zainul-abbas-862517381/)

---

⭐ If you found this project useful, consider giving it a star!
