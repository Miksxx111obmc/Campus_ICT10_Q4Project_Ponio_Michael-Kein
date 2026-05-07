from pyscript import document

class student:

    def __init__(self,name,section,subject):

        self.name = name
        self.section = section
        self.subject = subject

students = []

def add(e):

    name = document.getElementById("name").value
    sec = document.getElementById("sec").value
    sub = document.getElementById("sub").value

    students.append(student(name,sec,sub))

    document.getElementById("output").innerHTML = "student added"

def show(e):

    text = ""

    for s in students:

        text += s.name + "<br>"
        text += s.section + "<br>"
        text += s.subject + "<br><hr>"

    document.getElementById("output").innerHTML = text