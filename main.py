import json
from pathlib import Path
from abc import ABC, abstractmethod

database="School_data.json"

data={"Students":[] , "Teachers":[]}


if Path(database).exists():
    with open(database,'r') as f:
        content= f.read()
        if content:
            data=json.loads(content)
else:
    print("No database found. A new one will be created when you add a record.")

def save():
    with open(database,'w') as f:
        json.dump(data,f,indent=4)
            
class Persons(ABC):

    @abstractmethod
    def get_roles(self):
        pass

    @abstractmethod
    def register(self):
        pass

    @abstractmethod
    def show_details(self):
        pass

    @staticmethod
    def validate_email(email):
        # return "@" in email and "." in email
        if "@" in email and "." in email:
            return True
        else:
            return False


class Students(Persons):

    def get_roles(self):
        return "Students"

    def register(self):
        name= input("Enter your name:- ")
        age= int(input("Enter your age:- "))
        email= input("Enter your mail:- ")
        roll_no=input("Enter your roll no:- ")

        if not Persons.validate_email(email):
            print("Invalid email")
            return

        for i in data['Students']:
            if i['roll_no']==roll_no:
                print("Students already exists")
                return

        data['Students'].append({
            "name": name,
            "age" : age,
            "email": email,
            "roll_no" : roll_no,
            "grades" : {}


        })
        save()   
        print(f"Student {name} registered")     

    
    def show_details(self):
        roll_no=input("Enter the roll no of the student:- ")
        for s in data["Students"]:
            if s["roll_no"]==roll_no:
                grades=s["grades"]
                avg= sum(grades.values())/ len(grades) if grades else 0
                print(f"\nName : {s['name']}")
                print(f"Roll no : {s['roll_no']}")
                print(f"Grades : {grades}")
                print(f"Average : {avg}")
                return
        print("No Student of this roll no")



    def add_grade(self):
        roll_no=input("Enter the roll no of the student:- ")
        for i in data["Students"]:
            if i["roll_no"]==roll_no:
                subject=input("Enter the subject:- ")
                marks=float(input("Enter the marks of the subject:- "))
                i["grades"][subject]=marks
                save()
                print("Marks added")
                return
        print("Student not found")

       




class Teacher(Persons):
    def register(self):
        name= input("Enter your name:- ")
        age= int(input("Enter your age:- "))
        email= input("Enter your mail:- ")
        subject=input("Enter your subject name:- ")
        teacher_id=int(input("Enter your teacher id:- "))

        if not Persons.validate_email(email):
            print("Invalid email")
            return

        for i in data["Teachers"]:
            if i["teacher_id"]== teacher_id:
                print("Teacher already exists")
                return

        data["Teachers"].append({
            "name" : name,
            "age" : age,
            "email" : email,
            "subject" : subject,
            "teacher_id" : teacher_id
        })
        save()
        print(f"Teacher {name} registered successfully")
        



    def get_roles(self):
        return "Teacher"

    def show_details(self):
        id=int(input("Enter the teacher's id:- "))
        for t in data["Teachers"]:
            if t['teacher_id']==id:
                print(f"The name of the teacher is {t['name']}")
                print(f"The age of the teacher is {t['age']}")
                print(f"The email of the teacher is {t['email']}")
                return
        print("No teacher found")                                       







stud= Students()
teach= Teacher()





while True:
    print("\n===== School Management System =====")
    print("Press 1 to register a Student")
    print("Press 2 to register a Teacher")
    print("Press 3 to add Grades")
    print("Press 4 to show a Students details")
    print("Press 5 to show a Teacher details")
    print("Press 6 to Exit")

    try:
        choice = int(input("Press a number:-- "))

        if choice == 1:
            stud.register()
        elif choice == 2:
            teach.register()
        elif choice == 3:
            stud.add_grade()
        elif choice == 4:
            stud.show_details()
        elif choice == 5:
            teach.show_details()
        elif choice == 6:
            print("Goodbye!")
            break
        else:
            print("Invalid choice, please press a number from 1 to 6")
    except ValueError:
        print("Invalid input, please enter a number")
