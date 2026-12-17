import json
from pathlib import Path
from abc import ABC, abstractmethod

import streamlit as st

DATABASE = "School_data.json"


# ----------------------------- Data layer -----------------------------
def load_data():
    if Path(DATABASE).exists():
        with open(DATABASE, "r") as f:
            content = f.read()
            if content:
                return json.loads(content)
    return {"Students": [], "Teachers": []}


def save(data):
    with open(DATABASE, "w") as f:
        json.dump(data, f, indent=4)


if "data" not in st.session_state:
    st.session_state.data = load_data()

data = st.session_state.data


# ----------------------------- Domain classes -----------------------------
class Persons(ABC):
    @abstractmethod
    def get_roles(self):
        pass

    @staticmethod
    def validate_email(email):
        return "@" in email and "." in email


class Students(Persons):
    def get_roles(self):
        return "Students"

    def register(self, name, age, email, roll_no):
        if not Persons.validate_email(email):
            return False, "Invalid email"

        for i in data["Students"]:
            if i["roll_no"] == roll_no:
                return False, "Student already exists"

        data["Students"].append(
            {"name": name, "age": age, "email": email, "roll_no": roll_no, "grades": {}}
        )
        save(data)
        return True, f"Student {name} registered"

    def find(self, roll_no):
        for s in data["Students"]:
            if s["roll_no"] == roll_no:
                return s
        return None

    def add_grade(self, roll_no, subject, marks):
        s = self.find(roll_no)
        if not s:
            return False, "Student not found"
        s["grades"][subject] = marks
        save(data)
        return True, "Marks added"


class Teacher(Persons):
    def get_roles(self):
        return "Teacher"

    def register(self, name, age, email, subject, teacher_id):
        if not Persons.validate_email(email):
            return False, "Invalid email"

        for i in data["Teachers"]:
            if i["teacher_id"] == teacher_id:
                return False, "Teacher already exists"

        data["Teachers"].append(
            {
                "name": name,
                "age": age,
                "email": email,
                "subject": subject,
                "teacher_id": teacher_id,
            }
        )
        save(data)
        return True, f"Teacher {name} registered successfully"

    def find(self, teacher_id):
        for t in data["Teachers"]:
            if t["teacher_id"] == teacher_id:
                return t
        return None


stud = Students()
teach = Teacher()


# ----------------------------- Streamlit UI -----------------------------
st.set_page_config(page_title="School Management System", page_icon="🏫", layout="wide")
st.title("🏫 School Management System")

menu = st.sidebar.radio(
    "Menu",
    [
        "Register Student",
        "Register Teacher",
        "Add Grades",
        "Student Details",
        "Teacher Details",
        "All Students",
        "All Teachers",
    ],
)

st.sidebar.markdown("---")
st.sidebar.caption(f"Students: {len(data['Students'])} | Teachers: {len(data['Teachers'])}")


# --- Register Student ---
if menu == "Register Student":
    st.header("Register a Student")
    with st.form("register_student"):
        name = st.text_input("Name")
        age = st.number_input("Age", min_value=1, max_value=120, step=1)
        email = st.text_input("Email")
        roll_no = st.text_input("Roll No")
        submitted = st.form_submit_button("Register")

    if submitted:
        if not name or not roll_no:
            st.warning("Please fill in name and roll number.")
        else:
            ok, msg = stud.register(name, int(age), email, roll_no)
            st.success(msg) if ok else st.error(msg)


# --- Register Teacher ---
elif menu == "Register Teacher":
    st.header("Register a Teacher")
    with st.form("register_teacher"):
        name = st.text_input("Name")
        age = st.number_input("Age", min_value=1, max_value=120, step=1)
        email = st.text_input("Email")
        subject = st.text_input("Subject")
        teacher_id = st.number_input("Teacher ID", min_value=0, step=1)
        submitted = st.form_submit_button("Register")

    if submitted:
        if not name or not subject:
            st.warning("Please fill in name and subject.")
        else:
            ok, msg = teach.register(name, int(age), email, subject, int(teacher_id))
            st.success(msg) if ok else st.error(msg)


# --- Add Grades ---
elif menu == "Add Grades":
    st.header("Add Grades")
    if not data["Students"]:
        st.info("No students registered yet.")
    else:
        with st.form("add_grade"):
            roll_no = st.text_input("Student Roll No")
            subject = st.text_input("Subject")
            marks = st.number_input("Marks", min_value=0.0, max_value=100.0, step=0.5)
            submitted = st.form_submit_button("Add Grade")

        if submitted:
            ok, msg = stud.add_grade(roll_no, subject, float(marks))
            st.success(msg) if ok else st.error(msg)


# --- Student Details ---
elif menu == "Student Details":
    st.header("Student Details")
    roll_no = st.text_input("Enter Roll No")
    if st.button("Search"):
        s = stud.find(roll_no)
        if s:
            grades = s["grades"]
            avg = sum(grades.values()) / len(grades) if grades else 0
            st.write(f"**Name:** {s['name']}")
            st.write(f"**Roll No:** {s['roll_no']}")
            st.write(f"**Age:** {s['age']}")
            st.write(f"**Email:** {s['email']}")
            st.write("**Grades:**")
            st.table(grades if grades else {"No grades yet": ""})
            st.write(f"**Average:** {avg:.2f}")
        else:
            st.error("No student with this roll no")


# --- Teacher Details ---
elif menu == "Teacher Details":
    st.header("Teacher Details")
    teacher_id = st.number_input("Enter Teacher ID", min_value=0, step=1)
    if st.button("Search"):
        t = teach.find(int(teacher_id))
        if t:
            st.write(f"**Name:** {t['name']}")
            st.write(f"**Age:** {t['age']}")
            st.write(f"**Email:** {t['email']}")
            st.write(f"**Subject:** {t['subject']}")
        else:
            st.error("No teacher found")


# --- All Students ---
elif menu == "All Students":
    st.header("All Students")
    if data["Students"]:
        st.dataframe(
            [
                {
                    "Name": s["name"],
                    "Roll No": s["roll_no"],
                    "Age": s["age"],
                    "Email": s["email"],
                    "Grades": s["grades"],
                }
                for s in data["Students"]
            ],
            width="stretch",
        )
    else:
        st.info("No students registered yet.")


# --- All Teachers ---
elif menu == "All Teachers":
    st.header("All Teachers")
    if data["Teachers"]:
        st.dataframe(data["Teachers"], width="stretch")
    else:
        st.info("No teachers registered yet.")