
students = [
    {"id": 1, "name": "omesh"},
    {"id": 2, "name": "aman"},
    {"id": 3, "name": "harsh"},
]

while True:
    print("\n--- Student Management System ---")
    print("1. View student list")
    print("2. Add new student")
    print("3. Remove student data")
    print("4. Search student data")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == "1":
        print("\n--- Student List ---")

        if len(students) == 0:
            print("No student data available.")
        else:
            for student in students:
                print("ID:", student["id"], "| Name:", student["name"])

    elif choice == "2":
        print("\n--- Add New Student ---")
        name = input("Enter student name: ")

        new_id = len(students) + 1
        students.append({
            "id": new_id,
            "name": name
        })

        print("Student added successfully.")

    elif choice == "3":
        student_name = input("Enter student name to remove: ")

        for student in students:
            if student["name"].lower() == student_name.lower():
                students.remove(student)
                print("Student removed successfully.")
                break
        else:
            print("Student not found.")

    elif choice == "4":
        name = input("Enter student name to search: ").lower()
        found = False

        for student in students:
            if name in student["name"].lower():
                print("\nStudent found:")
                print("ID:", student["id"], "| Name:", student["name"])
                found = True

        if not found:
            print("Student not found.")

    elif choice == "5":
        print("Program closed. Thank you!")
        break

    else:
        print("Invalid choice. Please enter 1 to 5.")
        """

"""

print (" ")
print("----------------------------------------------------------------------")
print("*****************WLECOME TO STUDENT MANAGEMENT SYSTEM*****************")

sms=open("database.txt","a")

def viewname():
    sms=open("database.txt","r")
    for i in sms:
        print(i)
    sms.close()

def addname():
    sms=open("database.txt","a+")
    a=input("Enter the new Student name:")
    a=a+'\n'
    sms.write(a)
    print("student name added")
    sms.close()

def removename():
    sms=open("database.txt","a+")
    a=input("Search student name to Remove:")
    a=a+'\n'
    sms.seek(0)
    rn=sms.readlines()
    if a in rn:
        rn.remove(a)
        print("Remove Student Name from list",a)
        s=' '
        s=' '.join([str(i) for i in rn])
        f1=open('database.txt','w')
        f1.write(s)
        f1.close()
    else:
        print("student not found")
    sms.closed()

def searchname():
    sms=open("database.txt","r")
    a=input("search student name:")
    readfile=sms.read()
    if a in readfile:
        print("student found",a)
    else:
        print("student not found")
    sms.close()


while(True):
    print("----------------------------------------------------------------------")
    print("please choose any one options")
    print("1. To view student list")
    print("2. To add new list")
    print("3. To remove to list")
    print("4. To  search list")
    print("5. Exist")

    ch=int(input("Enter any choose"))

    if ch==1:
        viewname()
        
    elif ch==2:
        addname()

    elif ch==3:
        removename()

    elif ch==4:
        searchname()

    elif ch==5:
        exit()

    else:
        print("Wrong Entry")

    c=input("Do you want to continue y/n :")

    if(c=="y"):
        continue
    elif(c=="n"):
        break

