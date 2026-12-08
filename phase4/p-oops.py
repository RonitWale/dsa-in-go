from functools import reduce
student_list = []
class Student:
    def __init__(self, studentData):
        self.name = studentData['name']
        self.grade = studentData['grade']
        self.roll_no = studentData['roll_no']
        self.marks = studentData['marks']

    def __gt__(self, other):
        return reduce(lambda acc, x:acc+x, self.marks) > reduce(lambda acc, x:acc+x, other.marks)
while (True): 
    choice = int(input("Enter your Choice: "))

    if choice == 1:
        name = input("Enter the name: ")
        grade = int(input("Enter the grade here: "))
        roll_no = int(input("Enter the roll_no: "))
        marks = []
        for i in range (1,3): 
            mark = int(input(f"Enter {i}th subject marks: "))
            marks.append(mark)
        studentData = {'name': name, 'grade': grade, 'roll_no': roll_no, 'marks': marks}
        student_list.append(Student(studentData))
    elif choice == 2:
        for i in range(len(student_list)):
            print(student_list[i]["name"], student_list[i]["grade"], student_list[i]["roll_no"], student_list[i]["marks"])
    elif choice == 3: 
        student_1_roll = int(input('Enter 1st student roll_no for comparison: '))
        student_2_roll = int(input('Enter 2nd student roll_no for comparison: '))
        student_1 = list(filter(lambda x: x.roll_no == student_1_roll, student_list))
        student_2 = list(filter(lambda x: x.roll_no == student_2_roll, student_list))

        if student_1[0] > student_2[0] : 
            print(f"{student_1[0].roll_no} got more marks")
        else: 
            print(f"{student_2[0].roll_no} got more marks")
    else: break


