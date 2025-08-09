import random
def grade_calculator():
    print("-----------------------0-Grade Calculator-0-----------------------")
    score = input('Enter the student\'s score (18/20)')

    num, den = score.split('/')
    num = int(num) # Numerator
    den = int(den)  #denominator

    percentage = ( num / den ) * 100

    if percentage  >=  90:
        letter  = "A"
    if percentage  >=  80:
        letter  = "B"
    if percentage  >=  70:
        letter  = "C"
    if percentage  >=  60:
        letter  = "D"
    if percentage < 60:
        letter = "F"

    print(f" Percentage: {percentage:.2f}%")
    print(f" Letter Grade: {letter}")
    
def quiz_maker():
    print("\n--- Quiz Maker ---")
    questions = [ ]
    num_questions = int(input("How many questions do you want to add? "))
    for i in range(num_questions):
        q = input(f"Enter question {i+1}: ")
        a = input("Enter correct answer: ")
        questions.append((q, a))
    for i in range(32):
        print(" ")

    print("\n--- Take the Quiz ---")
    score = 0
    for q, a in questions:
        ans = input(q + " ")
        if ans.strip().lower() == a.strip().lower():
            print("Correct!")
            score += 1
        else:
            print(f"Wrong! The correct answer was: {a}")
    print(f"Your score: {score}/{num_questions}")
                

def student_picker():
    print("Student Picker")

    
while True:
    print("\nWelcome to TMT - Teacher Manage Tasks!")
    print("1. Grade Calculator")
    print("2. Quiz Maker")
    print("3. Homework Reminder")
    print("4. Student Picker")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        grade_calculator()
    elif choice == '2':
        quiz_maker()
    elif choice == '3':
        homework_reminder()
    elif choice == '4':
        student_picker()
    elif choice == '5':
        print("BYEEE!")
        break
    else:
        print("Invalid choice, try again.")
        break
