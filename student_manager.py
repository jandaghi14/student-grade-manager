import json

file_name = 'students.json'

class Student():
    students = {}
    def __init__(self, name):
        self.name = name
        self.grades = []
        #self.grades.append(grades)
        Student.students[name] = self
    def add_grade(self, grade):
        self.grades.append(grade)
    def remove_grade(self, index):
        if self.grades == []:
            raise ValueError("The grade list is empty")
        self.grades.pop(index)
    @property
    def get_average(self):
        if self.grades == []:
            raise ValueError("The grade list is empty")
        return round(sum(self.grades) / len(self.grades),2)
    
    def get_letter_grade(self):
        grade = self.get_average
        if grade < 60:
            return 'E'
        elif 60<=grade<=69:
            return 'D'
        elif 70<=grade<=79:
            return 'C'
        elif 80<=grade<=89:
            return 'B'
        elif 90<=grade<=100:
            return 'A' 
        else: 
            raise ValueError('Grade is not in the correct range (0-100)')
def save_students_json():
    try:
        if Student.students == []:
            raise Exception("The student list is empty and cannot be saved")
        student_raw_list = []    
        for student in Student.students.values():
            student_raw_list.append({student.name : student.grades})
        with open(file_name , 'w') as file:
            json.dump(student_raw_list , file , indent=4 )
    except FileNotFoundError as e:
        raise FileNotFoundError(f'File cannot be find is Saving mode : {e}')
def load_students_json():
    try:
        with open(file_name , "r") as file:
            loaded = json.load(file)
        for i in loaded:
            for name , grades in i.items():
                stu = Student(name)
                for grade in grades:
                    stu.add_grade(grade)
    except FileNotFoundError as e:
        raise FileNotFoundError(f'File cannot be find is Loading mode : {e}')

print("="*60)
print("Students Project")
print("="*60)
print("1 . Add new student")
print("2 . Add grade to existing student")
print("3 . Remove grade from student")
print("4 . View student's grades and average")
print("5 . View all students")
print("6 . Save data")
print("7 . Load data")
print("8 . Exit")            
print("9 . See menu again")

print("="*60)
try:
    while True:
        choice = input("Please enter the number (1-9):")
        if choice == '1':
            name = input("Please enter the student name:")
            student =Student(name)
            
        elif choice == '2' : 
            for student , obj in Student.students.items():
                print(f"Name: {student} , Grades: {obj.grades}")
            name = input('Please enter the name of the student you want to add grade:')
            if name not in Student.students:
                print('you entered wrong name.')
                continue
            try:
                grade = int(input(f"Please enter the grade you want to  add to for {name}:"))
                if not 0<=grade<=100:
                    print("Grade must be between 0 and 100!!!")
                    continue
                Student.students[name].add_grade(grade)
            except ValueError as e:
                print("Error in type grade. (must be digit between 0 and 100)")
        
        elif choice == '3' : 
            for student , obj in Student.students.items():
                print(f"Name: {student} , Grades: {obj.grades}")
            name = input('Please enter the name of the student you want to remove its grade:')
            if name not in Student.students:
                print('you entered wrong name.')
                continue
            print(f"List of grades of {name}:\n")
            grades =Student.students.get(name).grades
            for index , grade in enumerate(grades,1):
                print(index , grade)
            index = int(input('Please enter the score index  of the list you want to remove grade(press 0 to return):'))
            if index == 0:
                continue
            Student.students[name].remove_grade(index-1)
        elif choice == '4':
            for student , obj in Student.students.items():
                print(f"Name: {student} , Grades: {obj.grades} , Average: {obj.get_average}")
        elif choice == '5':
            for student , obj in Student.students.items():
                print(f"Name: {student} , Grades: {obj.grades}")
        elif choice == '6':
            save_students_json()
        elif choice == '7':
                load_students_json()
        elif choice == '8':
                save_students_json()
                print("GoodBye!")
                break
        elif choice == '9':
            print("="*60)
            print("Students Project")
            print("="*60)
            print("1 . Add new student")
            print("2 . Add grade to existing student")
            print("3 . Remove grade from student")
            print("4 . View student's grades and average")
            print("5 . View all students")
            print("6 . Save data")
            print("7 . Load data")
            print("8 . Exit")
            print("9 . See menu again")
            print("="*60)
except Exception as e:
    print(f"Error : {e}")



