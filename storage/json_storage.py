from models.student import Student
import json

def save_students(students):
    students_dict = []

    for student in students:
        key = ["roll_no", "name", "department", "semesters"]
        value = []

        value.append(student.roll_no)
        value.append(student.name)
        value.append(student.department)
        value.append(student.semesters)

        students_dict.append(dict(zip(key, value)))
    
    with open("data/students.json","w") as file:
        json.dump(students_dict,file,indent=4)

    return students_dict

def load_students():
    try:
        with open("data/students.json", "r") as file:
            data=json.load(file)
            students=[]
            for i in data:
                student = Student(i["roll_no"], i["name"], i["department"])
                i["semesters"]={int(key): value for key, value in i["semesters"].items()}
                student.semesters = i["semesters"]
                students.append(student)
        return students
    except FileNotFoundError:
        return []