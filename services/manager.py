from models.student import Student
from storage.json_storage import load_students
from storage.json_storage import save_students

class StudentManager:
    def __init__(self):
        saved_record=load_students()
        self.students=saved_record

    def add_student(self,roll_no,name,department):
        count=len(roll_no)
        flag=0
        for student in self.students:
            if roll_no==student.roll_no:
                flag=1
                break

        if not roll_no.strip() or count!=6 or not roll_no.isdigit() or flag==1:
            print("Invalid Roll number")
            return False
            
        else:
            if not name.strip() or not department.strip():
                print("Invalid name or Invalid department name")
                return False

            else:
                new_student = Student(roll_no, name, department)
                self.students.append(new_student)
                save_students(self.students)
                print("Student added!")

    def search_student(self,unknown):
        
       
        for student in self.students:
            
            if unknown==student.roll_no:
                
                return student
        return None
                
    def display_all_students(self):

        if self.students==[]:
            print("No student record")
        else:
            for student in self.students:
                student.display_details()

    def add_subject(self, roll_no):

        if self.search_student(roll_no) is None:
            print("Student not found!")
            return

        student = self.search_student(roll_no)

        semester = int(input("Enter semester: "))
        subject = input("Enter subject name: ")
        marks = int(input("Enter marks: "))

        if marks < 0 or marks > 100:
            print("Invalid marks!")
            return

        student.add_subject(semester, subject, marks)

        save_students(self.students)

        print("Subject added successfully!")

#remove

    def delete_student(self,roll_to_delete):
        
        if self.search_student(roll_to_delete) is None:
            print("Student not found!")
        else:
            student_to_delete=self.search_student(roll_to_delete)
            self.students.remove(student_to_delete)
            save_students(self.students)
            print("Student deleted successfully!")

#update
    def update_student(self,roll_to_update):

        if self.search_student(roll_to_update) is None:
            print("Student not found!")
        else:
            student_to_update=self.search_student(roll_to_update)

            choice=int(input("Enter 1 to update name,2 to update department and 3 for both"))
            if choice==1:
                new_name=input("Enter new name")
                student_to_update.name=new_name
                save_students(self.students)
                print("Details updated successfully!")
            elif choice==2:
                new_department=input("Enter new department")
                student_to_update.department=new_department
                save_students(self.students)
                print("Details updated successfully!")
            elif choice==3:
                new_name=input("Enter new name")
                student_to_update.name=new_name
                new_department=input("Enter new department")
                student_to_update.department=new_department
                save_students(self.students)
                print("Details updated successfully!")
            else:
                print("Invalid choice!")


    def update_marks(self, roll_no):
       
        if self.search_student(roll_no) is None:
                    print("Student not found!")
        else:
            student_to_update=self.search_student(roll_no)

            sem_to_update=int(input("Enter semester in which marks is to be changed"))
            if sem_to_update in student_to_update.semesters:
                sub_to_update=input("Enter subject whose marks is to changed")
                if sub_to_update in student_to_update.semesters[sem_to_update].keys():
                    new_marks=int(input("Enter new marks!"))
                    if new_marks>=0 and new_marks<=100:
                        student_to_update.semesters[ sem_to_update][sub_to_update]=new_marks
                        save_students(self.students)
                        print("Marks updated")
                    else:
                        print("Invalid Marks")
                    
                else:
                    print("Subject not exist")
            else:
                print("Semester not found!")


    #display result
    def display_result(self,roll_no):
        if self.search_student(roll_no) is None:
                            print("Student not found!")
        else:
            student_to_update=self.search_student(roll_no)
            sem=int(input("Enter semester:"))
            percentage=student_to_update.display_semester_result(sem)
            if percentage!=None:
                print("PERCENTAGE:",percentage)
                grade,result=student_to_update.calculate_grade(percentage)
                print("GRADE:", grade)
                print("RESULT:", result)
            else:
                 print("No record found!")

    