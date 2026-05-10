class Teacher:
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def show(self):
        print(f"name of student is {self.name}")
        print(f"roll number of student is {self.roll_no}")
        print("marks of student are:")

        for subject, marks in self.marks.items():
            print(f"{subject} : {marks}")


student = []
while True:

    choose = int(
        input(
            f"* Enter 1 to create report card\n* Enter 2 to see all student report card\n* Enter 3 to search student report card\n* press 4 to delete student repot card\n* press 5 to quit\nEnetr choice:"
        )
    )
    if choose == 1:
        namer = input("Enter name of student:")
        roll_num = int(input("Enter roll number of studemt"))
        markss = {}

        n = int(input("How many subject student have: "))

        for i in range(n):

            sub = input("Enter subject name: ")
            mar = int(input("Enter marks: "))

            markss[sub] = mar

        bacha = Teacher(namer, roll_num, markss)
        student.append(bacha)
        print("Report card created sucessfully")
    elif choose == 2:

        if len(student) == 0:

            print("No report card found")

        else:

            for i in student:

                i.show()
    elif choose == 3:
         search = int(input("Enter student Roll number: "))

         found = False

         for i in student:

                if i.roll_no == search:
                    i.show()
                    found = True

         if found == False:
                print("Student not found")

    
    elif choose == 4:
        delete = input("Enter name of student u want to delete: ")
        found = False
        for i in student:
            if i.name == delete:
                student.remove(i)
                found = True
                print("Student deleted successfully")

                break
        if found == False:
                print("No such student registered")        

    elif choose == 5:
        break

    else:
        print("invalid credintials")
