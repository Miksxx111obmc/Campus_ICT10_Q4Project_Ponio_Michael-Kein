import matplotlib.pyplot as plt

from pyscript import document
from pyscript import display

def make_chart(e):

    mon = int(document.getElementById("mon").value)
    tue = int(document.getElementById("tue").value)
    wed = int(document.getElementById("wed").value)
    thu = int(document.getElementById("thu").value)
    fri = int(document.getElementById("fri").value)

    days = ["Mon","Tue","Wed","Thu","Fri"]

    absences = []

    absences.append(mon)
    absences.append(tue)
    absences.append(wed)
    absences.append(thu)
    absences.append(fri)

    plt.clf()

    plt.plot(days,absences)

    plt.plot(days,absences,"o")

    plt.xlabel("Days")

    plt.ylabel("Absent Students")

    plt.title("Weekly Absences")

    plt.grid()

    display(plt, target="chart_div", append=False)