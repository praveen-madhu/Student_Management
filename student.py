class stu:
    
    def __init__(self):
        self.student = {}

    def addStudent(self):
        self.stu_id = int(input("Enter the roll number: "))
        self.name = input("Enter the Student name: ")
        self.mark = int(input("Enter the mark of student: "))

        #grade calculation
        if self.mark >= 90:
            self.grade = "A"
        elif self.mark >= 50:
            self.grade = "Pass"
        else:
            self.grade = "Fail"
            
        #storing the information
        self.student[self.stu_id] = {"name": self.name,"mark": self.mark, "grade" : self.grade}
        
    def view_stu(self,input_id):
        # self.input_id = input_id
        # for i,j in self.student.items():
        #     if self.input_id != i:
        #         print("no id found")
        #     if self.input_id == i:
        #         print(f"Student Roll Number: {i}")
        #         for k in j:
        #             print(k.title(),j[k] , end="|")
        #         print()
        if input_id in self.student:
            data = self.student[input_id]
            print(f"\nStudent Roll Number: {input_id}")
            print(f"Name: {data["name"]} | Mark: {data["mark"]} | Grade: {data["grade"]}")
        else:
            print("No ID found")

    def view_all(self):
        if not self.student:
            print("No Students found")

        for id,data in self.student.items():
            print(f"Student Roll: {id} | Name: {data["name"]} | Mark: {data["mark"]} | Grade: {data["grade"]}")
            
obj = stu()
while True:
    print("1. Add Student")
    print("2. View Student by ID")
    print("3. View All Student")
    print("4. Exit")
    try:
        opt = int(input("Enter the option: "))
    except ValueError:
        print("print valid input")
        continue

    if opt == 1:
        obj.addStudent()
    elif opt == 2:
        while True:
            try:
                input_id = int(input("Enter the Student ID: "))
                obj.view_stu(input_id)
                break
            except:
                print("Invalid ID, Enter the valid ID")
    elif opt == 3:
        obj.view_all()
    elif opt == 4:
        print("Operation ended")
        break
    else:
        print("Invalid option...choose options between 1 to 4 ")

    