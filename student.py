class stu:
    
    def __init__(self):
        self.student = {}

    def addStudent(self):
        # self.stu_id = stu_id
        # self.name = name
        # self.mark = mark
        if self.student == None:
            return 0
        else:
            self.stu_id = int(input("Enter the roll number: "))
            self.name = input("Enter the Student name: ")
            self.mark = int(input("Enter the mark of student: "))
            self.student[self.stu_id] = {"name": self.name,"marks": self.mark}
            # break
        
    def view_stu(self,input_id):

        self.input_id = input_id
        n = len(self.student["stu_id"])
        for i in range(0,n):
            if self.input_id != self.student[i]:
                print("no id found")
            else:
                self.input_id == self.student[i]
                print(self.student[i]["name"])
                print(self.student[i]["mark"])
                break
  
obj = stu()
while True:
    print("1. Add Student")
    print("2. View Students")
    print("3. Exit")

    opt = int(input("Enter the option: "))

    if opt == 1:
        obj.addStudent()
    elif opt == 2:
        input_id = int(input("Enter the Student id to print details: "))
        obj.view_stu(input_id)
    elif opt == 3:
        print("operation end")
        break