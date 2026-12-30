# Student Details Using Keyword Arguments
def student_details(n,a, c ="B.Tech"):
    name = n 
    age = a
    course = c

    print(name,age,course)

student_details("Rahul", 20)

student_details(n="Priya", a=21, c="AI & ML")


