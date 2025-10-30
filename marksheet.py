def make_hyderabad_marksheet():
    print("\n===============================================")
    print("   BOARD OF INTERMEDIATE & SECONDARY EDUCATION")
    print("             HYDERABAD BOARD")
    print("===============================================\n")

    # Student Info
    name = input("Enter Student Name: ")
    father_name = input("Enter Father's Name: ")
    roll = input("Enter Roll Number: ")

    print("\nEnter marks for each subject:\n")

    subjects = {
        "English": {"Theory": 0, "Practical": 0, "Max_Theory": 100, "Max_Practical": 0},
        "Urdu": {"Theory": 0, "Practical": 0, "Max_Theory": 100, "Max_Practical": 0},
        "Islamiat": {"Theory": 0, "Practical": 0, "Max_Theory": 100, "Max_Practical": 0},
        "Mathematics": {"Theory": 0, "Practical": 0, "Max_Theory": 100, "Max_Practical": 0},
        "Physics": {"Theory": 0, "Practical": 0, "Max_Theory": 85, "Max_Practical": 15},
        "Chemistry": {"Theory": 0, "Practical": 0, "Max_Theory": 85, "Max_Practical": 15},
        "Biology": {"Theory": 0, "Practical": 0, "Max_Theory": 85, "Max_Practical": 15},
    }

    # Input marks for each subject
    for sub, marks in subjects.items():
        # Theory marks
        while True:
            try:
                theory = int(input(f"{sub} (Theory /{marks['Max_Theory']}): "))
                if 0 <= theory <= marks['Max_Theory']:
                    subjects[sub]["Theory"] = theory
                    break
                else:
                    print(f"Error: Theory marks must be between 0 and {marks['Max_Theory']}.")
            except ValueError:
                print("Please enter a valid number.")

        # Practical marks (only if applicable)
        if marks["Max_Practical"] > 0:
            while True:
                try:
                    practical = int(input(f"{sub} (Practical /{marks['Max_Practical']}): "))
                    if 0 <= practical <= marks["Max_Practical"]:
                        subjects[sub]["Practical"] = practical
                        break
                    else:
                        print(f"Error: Practical marks must be between 0 and {marks['Max_Practical']}.")
                except ValueError:
                    print("Please enter a valid number.")

    # Calculate totals
    total_obtained = sum(m["Theory"] + m["Practical"] for m in subjects.values())
    total_marks = sum(m["Max_Theory"] + m["Max_Practical"] for m in subjects.values())
    percentage = (total_obtained / total_marks) * 100

    # Grade logic
    if percentage >= 80:
        grade = "A+"
    elif percentage >= 70:
        grade = "A"
    elif percentage >= 60:
        grade = "B"
    elif percentage >= 50:
        grade = "C"
    elif percentage >= 33:
        grade = "D"
    else:
        grade = "FAIL"

    # Display Marksheet
    print("\n===============================================")
    print("         HYDERABAD BOARD MARKSHEET")
    print("===============================================")
    print(f"Student Name : {name}")
    print(f"Father's Name: {father_name}")
    print(f"Roll Number  : {roll}")
    print("\n{:<15}{:<10}{:<10}{:<10}".format("Subject", "Theory", "Practical", "Total"))
    print("-" * 45)

    for sub, m in subjects.items():
        total = m["Theory"] + m["Practical"]
        print("{:<15}{:<10}{:<10}{:<10}".format(sub, m["Theory"], m["Practical"], total))

    print("\nTotal Marks   :", total_marks)
    print("Marks Obtained:", total_obtained)
    print(f"Percentage    : {percentage:.2f}%")
    print("Grade         :", grade)
    print("===============================================")
    print("     *** End of Hyderabad Board Marksheet ***\n")


# ✅ Main Program Loop
if __name__ == "__main__":
    while True:
        make_hyderabad_marksheet()
        again = input("Do you want to create another marksheet? (yes/no): ").strip().lower()
        if again != "yes":
            print("\nProgram Ended. Thank you for using Hyderabad Board Marksheet System.")
            break
