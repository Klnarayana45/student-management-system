
class StudentClass:
    classes = {}

    def __init__(self, name):
        self.name = name
        self.studentList = []
        StudentClass.classes[name] = self


class Student:
    school_name = "ABC School"
    student_dictionary = {}

    def __init__(self):
        self.roll_no = input("\tEnter roll number: ")
        self.name = input("\tEnter student name: ")
        self.address = input("\tEnter address: ")
        class_name = input("\tEnter class name: ")

        if class_name in StudentClass.classes:
            self.student_class = StudentClass.classes[class_name]
        else:
            self.student_class = StudentClass(class_name)

        self.student_class.studentList.append(self)

    def getStudent(self):
        print(f"\tRoll No: {self.roll_no}")
        print(f"\tName: {self.name}")
        print(f"\tAddress: {self.address}")
        print(f"\tClass: {self.student_class.name}")
        print()

    def updateStudent(self):
        self.name = input("\tEnter new name: ")
        self.address = input("\tEnter new address: ")
        print("\tStudent details updated successfully")

    @classmethod
    def updateSchoolName(cls, name):
        cls.school_name = name

    @classmethod
    def getTotalStudentCounts(cls):
        return len(cls.student_dictionary)


def main():
    print(f"--Welcome to {Student.school_name} school--\n")
    print("\t1) To get student details")
    print("\t2) To add new student")
    print("\t3) To remove student")
    print("\t4) To update student details")
    print("\t5) To update school name")
    print("\t6) To get total number of students in school")
    print("\t7) To get all students details")
    print("\t8) To get students of a class")

    option = input("Enter any above given option: ")
    print()

    if option == "1":
        roll_no = input("\tEnter the roll number of a student: ")
        if roll_no in Student.student_dictionary:
            Student.student_dictionary[roll_no].getStudent()
        else:
            print("\t\tYou entered the wrong roll number")

    elif option == "2":
        new_student = Student()
        Student.student_dictionary[new_student.roll_no] = new_student

    elif option == "3":
        roll_no = input("\tEnter the roll number of a student: ")
        if roll_no in Student.student_dictionary:
            student = Student.student_dictionary.pop(roll_no)
            student.student_class.studentList.remove(student)
            print(f"\t\t{roll_no} Student deleted successfully")
        else:
            print("\t\tNo student there to delete")

    elif option == "4":
        roll_no = input("\tEnter the roll number of a student: ")
        if roll_no in Student.student_dictionary:
            Student.student_dictionary[roll_no].updateStudent()
        else:
            print("\n\t\tYou entered the wrong roll number")

    elif option == "5":
        new_school_name = input("\tEnter the new school name: ")
        Student.updateSchoolName(new_school_name)
        print("School name changed successfully")

    elif option == "6":
        print("Total number of students in school:",
              Student.getTotalStudentCounts())

    elif option == "7":
        if Student.student_dictionary:
            print("Total number of students in school:",
                  Student.getTotalStudentCounts())
            print("\nTotal students list with details\n")
            for sNo, student in enumerate(Student.student_dictionary.values(), 1):
                print("Student-", sNo)
                student.getStudent()
        else:
            print("\tNo students there")

    elif option == "8":
        class_name = input("\tEnter the class name: ")
        if class_name in StudentClass.classes:
            students = StudentClass.classes[class_name]
            print(f"\nStudents of class {students.name}")
            print(f"Total students: {len(students.studentList)}\n")
            for sNo, student in enumerate(students.studentList, 1):
                print("Student-", sNo)
                student.getStudent()
        else:
            print("\nYou entered wrong class or no students there")

    else:
        print("\nInvalid option")


if __name__ == "__main__":
    option = "y"
    while option.lower() == "y":
        main()
        option = input("\nDo you want to continue [y/n?]: ")
        print()

















































# Encapsulation = Data hiding
# Inheritance = Code reuse
# Polymorphism = Many forms
# Abstraction = Implementation hiding

# 1️⃣ Class

# Definition:
# A class is a blueprint or template used to create objects. It defines the properties (variables) and behaviors (methods) of an object.

# 2️⃣ Object

# Definition:
# An object is a real-world instance of a class. It represents actual data and can access the methods defined in the class.

# 3️⃣ Encapsulation

# Definition:
# Encapsulation is the process of wrapping data (variables) and methods into a single unit (class) and restricting direct access to data using access modifiers.

# 4️⃣ Inheritance

# Definition:
# Inheritance is a mechanism where one class acquires the properties and behaviors of another class, enabling code reusability.

# 5️⃣ Polymorphism

# Definition:
# Polymorphism means one method name having multiple forms or behaviors, depending on the context or object.

# 6️⃣ Abstraction

# Definition:
# Abstraction is the process of hiding implementation details and showing only essential features to the user.

# 7️⃣ Interface

# Definition:
# An interface is a collection of abstract methods that defines what a class should do, without specifying how it should do it.

# 8️⃣ Constructor

# Definition:
# A constructor is a special method that is automatically invoked when an object is created and is used to initialize the object.

# 9️⃣ Method Overloading

# Definition:
# Method overloading allows multiple methods with the same name but different parameters in the same class.

# 🔟 Method Overriding

# Definition:
# Method overriding occurs when a child class provides a specific implementation of a method already defined in its parent class.

# 1️⃣1️⃣ Association

# Definition:
# Association represents a relationship between two separate classes that are connected through their objects.

# 1️⃣2️⃣ Aggregation

# Definition:
# Aggregation is a weak “has-a” relationship where the child object can exist independently of the parent.

# 1️⃣3️⃣ Composition

# Definition:
# Composition is a strong “has-a” relationship where the child object cannot exist independently of the parent.

