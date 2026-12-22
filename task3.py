import pandas as pd
import os
from data import data
import matplotlib.pyplot as plt


file = "students.xlsx"
total_file = "total.xlsx"

if not os.path.exists(file):

    df = pd.DataFrame(data)
    df.to_excel(file, index=False)


def calculate():

    df = pd.read_excel(file)

    subjects = ["Tamil", "English", "Maths", "Science", "Computer"]

    df["Total"] = df[subjects].sum(axis=1)

    df["Result"] = df[subjects].apply(
        lambda row: "PASS" if all(row >= 35) else "FAIL",
        axis=1
    )

    result = df[["ID", "Name", "Total", "Result"]]

    result.to_excel(total_file, index=False)
def insert():

    df = pd.read_excel(file)

    sid = int(input("Enter ID: "))

    if sid in df["ID"].values:
        print("ID Already Exists")
        return

    name = input("Enter Name: ")
    dept = input("Enter Department: ")
    age = int(input("Enter Age: "))
    tamil = int(input("Enter Tamil Mark: "))
    english = int(input("Enter English Mark: "))
    maths = int(input("Enter Maths Mark: "))
    science = int(input("Enter Science Mark: "))
    computer = int(input("Enter Computer Mark: "))

    marks = [tamil, english, maths, science, computer]

    if any(mark < 0 or mark > 100 for mark in marks):
        print("Invalid Marks! Enter marks between 0 and 100")
        return

    new_data = pd.DataFrame([{
        "ID": sid,
        "Name": name,
        "Age": age,
        "Department": dept,
        "Tamil": tamil,
        "English": english,
        "Maths": maths,
        "Science": science,
        "Computer": computer
    }])

    df = pd.concat([df, new_data], ignore_index=True)

    df = df.sort_values(by="ID").reset_index(drop=True)
    df.to_excel(file, index=False)

    calculate()

    print("Student Inserted Successfully!")


# View
def view():

    df = pd.read_excel(file)

    print("\n1. View All")
    print("2. View Single")

    ch = input("Enter Choice: ")

    if ch == "1":

        print(df.to_string(index=False))

    elif ch == "2":

        sid = int(input("Enter ID: "))

        result = df[df["ID"] == sid]

        if not result.empty:
            print(result.to_string(index=False))
        else:
            print("Student Not Found")


# Update
def update():

    df = pd.read_excel(file)

    sid = int(input("Enter ID: "))

    if sid not in df["ID"].values:
        print("Student Not Found")
        return

    print("\n1. Update Name")
    print("2. Update Department")
    print("3. Update Marks")

    ch = input("Enter Choice: ")

    if ch == "1":

        name = input("Enter New Name: ")
        df.loc[df["ID"] == sid, "Name"] = name

    elif ch == "2":

        dept = input("Enter New Department: ")
        df.loc[df["ID"] == sid, "Department"] = dept

    elif ch == "3":

        print("\n1. Tamil")
        print("2. English")
        print("3. Maths")
        print("4. Science")
        print("5. Computer")

        sub = input("Select Subject: ")

        subjects = {
            "1": "Tamil",
            "2": "English",
            "3": "Maths",
            "4": "Science",
            "5": "Computer"
        }

        if sub not in subjects:
            print("Invalid Subject")
            return

        mark = int(input("Enter New Mark: "))

        if mark < 0 or mark > 100:
            print("Invalid Mark")
            return

        df.loc[df["ID"] == sid, subjects[sub]] = mark

    else:
        print("Invalid Choice")
        return

    df.to_excel(file, index=False)

    calculate()

    print("Student Updated Successfully!")


# Delete
def delete():

    df = pd.read_excel(file)

    sid = int(input("Enter ID: "))

    if sid not in df["ID"].values:
        print("Student Not Found")
        return

    df = df[df["ID"] != sid]

    df.to_excel(file, index=False)

    calculate()

    print("Student Deleted Successfully!")

def enter_marks():

    df = pd.read_excel(file)

    sid = int(input("Enter Student ID: "))

    if sid not in df["ID"].values:
        print("Student Not Found")
        return

    print("Enter 5 Subject Marks")

    tamil = int(input("Tamil: "))
    english = int(input("English: "))
    maths = int(input("Maths: "))
    science = int(input("Science: "))
    computer = int(input("Computer: "))

    marks = [tamil, english, maths, science, computer]

    if any(mark < 0 or mark > 100 for mark in marks):
        print("Invalid Marks")
        return

    df.loc[df["ID"] == sid, "Tamil"] = tamil
    df.loc[df["ID"] == sid, "English"] = english
    df.loc[df["ID"] == sid, "Maths"] = maths
    df.loc[df["ID"] == sid, "Science"] = science
    df.loc[df["ID"] == sid, "Computer"] = computer

    df.to_excel(file, index=False)

    calculate()

    print("Marks Entered Successfully!")
# View Total
def view_total():

    calculate()

    df = pd.read_excel(total_file)

    print("\nSTUDENT TOTAL MARKS")

    print(df[["ID", "Name", "Total"]].to_string(index=False))

def view_result():

    calculate()

    df = pd.read_excel(total_file)

    print("\nSTUDENT RESULTS")

    print(df[["ID", "Name", "Total", "Result"]].to_string(index=False))



import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Polygon


def show_flowchart():

    import matplotlib.pyplot as plt
    from matplotlib.patches import FancyBboxPatch

    fig, ax = plt.subplots(figsize=(12, 14))

    ax.set_xlim(0, 12)
    ax.set_ylim(0, 18)
    ax.axis("off")

    def box(x, y, text, color="lightblue"):
        shape = FancyBboxPatch(
            (x, y), 4, 0.8,
            boxstyle="round,pad=0.1",
            facecolor=color,
            edgecolor="black"
        )
        ax.add_patch(shape)
        ax.text(x+2, y+0.4, text,
                ha="center", va="center", fontsize=10)

    def arrow(x1, y1, x2, y2):
        ax.annotate(
            "",
            xy=(x2, y2),
            xytext=(x1, y1),
            arrowprops=dict(arrowstyle="->")
        )

    box(4, 16.5, "START", "lightgreen")
    box(4, 15, "Display Main Menu")
    box(4, 13.5, "Enter Choice")

    arrow(6, 16.5, 6, 15.8)
    arrow(6, 15, 6, 14.3)

    box(0.5, 11, "Insert / View")
    box(4, 11, "Update / Delete")
    box(7.5, 11, "Total / Result")
    box(4, 9, "Charts / Flowchart")

    arrow(6, 13.5, 2.5, 11.8)
    arrow(6, 13.5, 6, 11.8)
    arrow(6, 13.5, 9.5, 11.8)
    arrow(6, 13.5, 6, 9.8)

    box(0.5, 7, "Read / Modify Excel")
    box(4, 7, "Calculate / Display")
    box(7.5, 7, "Generate Charts")

    arrow(2.5, 11, 2.5, 7.8)
    arrow(6, 11, 6, 7.8)
    arrow(9.5, 11, 9.5, 7.8)
    arrow(6, 9, 6, 7.8)

    box(4, 5, "Return to Main Menu", "orange")
    arrow(2.5, 7, 6, 5.8)
    arrow(6, 7, 6, 5.8)
    arrow(9.5, 7, 6, 5.8)

    box(4, 3.5, "Exit?", "lightyellow")
    box(4, 1.5, "THANK YOU - END", "lightgreen")

    arrow(6, 5, 6, 4.3)
    arrow(6, 3.5, 6, 2.3)

    plt.title(
        "STUDENT MANAGEMENT SYSTEM - COMMON FLOWCHART",
        fontsize=14,
        fontweight="bold"
    )

    plt.tight_layout()
    plt.show()

# Charts
def charts():

    while True:

        calculate()

        df = pd.read_excel(file)
        total = pd.read_excel(total_file)

        print("\n===== STUDENT CHARTS =====")
        print("1. Subject Wise Bar Chart")
        print("2. Total Marks Bar Chart")
        print("3. Result Pie Chart")
        print("4. Marks Histogram")
        print("5. Student Performance Line Chart")
        print("6. All Charts")
        print("7. Back")

        ch = input("Enter Choice: ")

        # Bar Chart
        if ch == "1":

            print("\n1. Tamil")
            print("2. English")
            print("3. Maths")
            print("4. Science")
            print("5. Computer")

            sub = input("Select Subject: ")

            subjects = {
                "1": "Tamil",
                "2": "English",
                "3": "Maths",
                "4": "Science",
                "5": "Computer"
            }

            if sub not in subjects:
                print("Invalid Subject")
                continue

            subject = subjects[sub]

            plt.bar(df["Name"], df[subject])
            plt.xlabel("Student Name")
            plt.ylabel("Marks")
            plt.title(subject + " Marks")
            plt.xticks(rotation=45)
            plt.tight_layout()
            plt.show()

        # Total Bar Chart
        elif ch == "2":

            plt.bar(total["Name"], total["Total"])
            plt.xlabel("Student Name")
            plt.ylabel("Total Marks")
            plt.title("Total Marks Analysis")
            plt.xticks(rotation=45)
            plt.tight_layout()
            plt.show()

        # Pie Chart
        elif ch == "3":

            result = total["Result"].value_counts()

            plt.pie(
                result,
                labels=result.index,
                autopct="%1.1f%%",
                startangle=90
            )

            plt.title("Student Pass and Fail Analysis")
            plt.show()

        # Histogram
        elif ch == "4":

            subjects = ["Tamil", "English", "Maths",
                        "Science", "Computer"]

            plt.hist(
                df[subjects].values.flatten(),
                bins=10,
                edgecolor="black"
            )

            plt.xlabel("Marks")
            plt.ylabel("Frequency")
            plt.title("Student Marks Histogram")
            plt.show()

        # Line Chart
        elif ch == "5":

            plt.plot(
                total["Name"],
                total["Total"],
                marker="o"
            )

            plt.xlabel("Student Name")
            plt.ylabel("Total Marks")
            plt.title("Student Performance Analysis")
            plt.xticks(rotation=45)
            plt.grid(True)
            plt.tight_layout()
            plt.show()

        # All Charts
        elif ch == "6":

            subjects = ["Tamil", "English", "Maths",
                        "Science", "Computer"]

            for subject in subjects:

                plt.bar(df["Name"], df[subject])
                plt.title(subject + " Marks")
                plt.xlabel("Student Name")
                plt.ylabel("Marks")
                plt.xticks(rotation=45)
                plt.tight_layout()
                plt.show()

            plt.bar(total["Name"], total["Total"])
            plt.title("Total Marks Analysis")
            plt.xticks(rotation=45)
            plt.tight_layout()
            plt.show()

            result = total["Result"].value_counts()

            plt.pie(
                result,
                labels=result.index,
                autopct="%1.1f%%"
            )

            plt.title("Pass and Fail Analysis")
            plt.show()

            plt.hist(
                df[subjects].values.flatten(),
                bins=10,
                edgecolor="black"
            )

            plt.title("Student Marks Histogram")
            plt.xlabel("Marks")
            plt.ylabel("Frequency")
            plt.show()

            plt.plot(
                total["Name"],
                total["Total"],
                marker="o"
            )

            plt.title("Student Performance")
            plt.xticks(rotation=45)
            plt.grid(True)
            plt.tight_layout()
            plt.show()

        elif ch == "7":
            break

        else:
            print("Invalid Choice")

# Main Program

calculate()

while True:

    print("\n===== STUDENT MANAGEMENT SYSTEM =====")

    print("1. Insert")
    print("2. View")
    print("3. Update")
    print("4. Delete")
    print("5. View Total Marks")
    print("6. View Result")
    print("7. Charts")
    print("8. Flowchart")
    print("9. Exit")

    ch = input("Enter Choice: ")

    if ch == "1":
        insert()

    elif ch == "2":
        view()

    elif ch == "3":
        update()

    elif ch == "4":
        delete()

    elif ch == "5":
        view_total()

    elif ch == "6":
        view_result()

    elif ch == "7":
        charts()

    elif ch == "8":
        show_flowchart()

    elif ch == "9":
        print("Thank You!")
        break

    else:
        print("Invalid Choice")
