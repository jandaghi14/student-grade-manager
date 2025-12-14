import pytest
from student_manager import Student

def test_add_grade():
    student = Student("John")
    student.add_grade(85)
    assert 85 in student.grades
    assert len(student.grades) == 1
    
def test_get_average():
    student = Student("John")
    student.add_grade(30)
    student.add_grade(40)
    assert student.get_average == 35
    

def test_letter_grade():
    student = Student("John")
    student.add_grade(30)
    student.add_grade(40)
    assert student.get_letter_grade() == 'E'
   

def test_remove_grade():
    student = Student("John")
    student.add_grade(30)
    student.add_grade(40)
    student.remove_grade(0)
    assert len(student.grades) == 1
    assert student.grades[0] == 40
    

def test_error_handling_remove():
    student = Student("John")
    with pytest.raises(ValueError):
        student.remove_grade(1)
def test_error_handling_average():
    student = Student("John")
    with pytest.raises(ValueError):
        student.get_average()