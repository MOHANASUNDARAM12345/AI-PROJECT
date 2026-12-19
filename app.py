
# =====================================================
# JJCET SMART COLLEGE ASSISTANT
# =====================================================

from dotenv import load_dotenv

from gemini_service import get_answer_with_fallback

load_dotenv()

# Welcome Screen

print("=" * 55)
print("          J.J. COLLEGE OF")
print("       ENGINEERING AND TECHNOLOGY")
print("=" * 55)
print("                  AUTONOMOUS")
print("                     NBA")
print("       SOWDAMBIKAA GROUP OF INSTITUTIONS")
print("=" * 55)

print("       WELCOME TO JJCET SMART ASSISTANT")
print("=" * 55)

print("College: J.J. College of Engineering and Technology")
print("Location: Tiruchirappalli, Tamil Nadu")

# Student Welcome

student_name = input("\nEnter your name: ").strip().title()

print("\nWelcome,", student_name + "!")
print("I am your JJCET Smart College Assistant.")

print("""
=======================================================
                 HOW CAN I HELP YOU?
=======================================================

You can ask me about:

1. College Information
2. Departments and Courses
3. Library Facilities
4. Bus and Transport
5. Hostel Facilities
6. Training and Placement
7. Examination and Timetable
8. Admission Information
9. Contact Details

Type 'bye' to exit.
=======================================================
""")


# =====================================================
# CHATBOT KNOWLEDGE BASE (shared with the web app, imported above)
# =====================================================


# =====================================================
# MAIN CHATBOT LOOP
# =====================================================

while True:

    question = input(
        "\nAsk your question (type bye to exit): "
    )

    if question.lower().strip() == "bye":

        print("\n" + "=" * 55)
        print("Thank you for using JJCET Smart College Assistant!")
        print("Have a great day,", student_name + "!")
        print("=" * 55)

        break

    answer = get_answer_with_fallback(question)

    print("\nBOT:", answer)
