
class Student:
    def __init__(self,roll_no,name,department):
        self.roll_no=roll_no
        self.name=name
        self.department=department
        self.semesters = {}

    def display_details(self):
        print(self.roll_no)
        print(self.name)
        print(self.department)

    def add_subject(self,semester,subject,marks):
        if not semester in self.semesters:
            self.semesters[semester]={}
       
        self.semesters[semester][subject]=marks
        

    def display_semester_result(self,semester):
        if semester not in self.semesters:
            print("Semester not found!")
        else:
            for subject,marks in self.semesters[semester].items():
                print(subject , marks)

            total_sum= sum(self.semesters[semester].values())
            print("MARKS SCORED:",total_sum)
            total_subject=len(self.semesters[semester])
            print("TOTAL SUBJECT:",total_subject)
            if total_subject==0:
                percentage=None
                print("No subject records available!")
            else:
                percentage=(total_sum/(total_subject*100))*100
                print("PERCENTAGE:",percentage)
                return percentage

    def calculate_grade(self,percentage):
        if percentage==None:
           return "Semester not found!","Semester not found!"
        else:

            if percentage >= 90:
                grade = "O"
            elif percentage >= 80:
                grade = "E"
            elif percentage >= 70:
                grade = "A"
            elif percentage >= 60:
                grade = "B"
            elif percentage >= 50:
                grade = "C"
            elif percentage >= 40:
                grade = "D"
            else:
                grade = "F"

            result = "FAIL" if grade == "F" else "PASS"
            return grade, result