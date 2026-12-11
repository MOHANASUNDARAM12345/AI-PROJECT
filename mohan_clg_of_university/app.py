
# =====================================================
# JJCET SMART COLLEGE ASSISTANT
# =====================================================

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
# CHATBOT KNOWLEDGE BASE
# =====================================================

def get_answer(question):

    question = question.lower().strip()

    # 1. College Information

    if any(word in question for word in
           ["college", "jjcet", "about college", "about jjcet"]):

        return """
=======================================================
       J.J. COLLEGE OF ENGINEERING AND TECHNOLOGY
                    AUTONOMOUS
=======================================================

WELCOME TO JJCET!

J.J. College of Engineering and Technology (JJCET)
is an autonomous engineering institution located
in Tiruchirappalli, Tamil Nadu.

INSTITUTIONAL PROFILE
-------------------------------------------------------
Institution Name : J.J. College of Engineering
                   and Technology
Established      : 1994
Status           : Autonomous
NBA              : NBA emblem
Institutional Group : Sowdambikaa Group of Institutions
Location         : Tiruchirappalli, Tamil Nadu, India

ABOUT JJCET
-------------------------------------------------------
JJCET is committed to academic excellence,
technical education, innovation and the overall
development of students.

The institution aims to prepare students with
knowledge, practical skills and professional
competencies for their future careers.

For more information, visit the official website:

https://jjcet.ac.in/

Thank you for your interest in JJCET!
=======================================================
"""

    # 2. Autonomous Information

    elif "autonomous" in question:

        return """
=======================================================
              AUTONOMOUS STATUS
=======================================================

J.J. College of Engineering and Technology
is identified as an AUTONOMOUS institution.

Autonomous status provides an institution with
academic flexibility under applicable university
and regulatory guidelines.

For academic regulations and curriculum details,
visit the official college website:

https://jjcet.ac.in/
=======================================================
"""

    # 3. NBA Information

    elif "nba" in question:

        return """
=======================================================
                  NBA INFORMATION
=======================================================

The NBA emblem is displayed in the JJCET
institutional identity.

NBA stands for National Board of Accreditation.

NBA accreditation evaluates the quality of
technical education programmes based on
specified accreditation criteria.

For programme-wise accreditation status and
validity details, refer to official records.

Website:
https://www.nbaind.org/
=======================================================
"""

    # 4. Departments and Courses

    elif any(word in question for word in
             ["department", "departments", "course", "courses"]):

        return """
=======================================================
             DEPARTMENTS AND COURSES
=======================================================

JJCET offers engineering and other academic
programmes.

Students can explore:

- Undergraduate Programmes
- Postgraduate Programmes
- Engineering Departments
- Management Programmes

For the latest course list and department details,
visit:

https://jjcet.ac.in/
=======================================================
"""

    # 5. Library

    elif any(word in question for word in
             ["library", "book", "books", "reading"]):

        return """
=======================================================
                 LIBRARY FACILITIES
=======================================================

The JJCET Central Library supports students
and faculty in academic and research activities.

LIBRARY SERVICES
-------------------------------------------------------
- Book borrowing and returning
- Book renewal
- Reference services
- Digital learning resources
- Journals and e-resources

For current working hours and library rules,
visit the official college website:

https://jjcet.ac.in/
=======================================================
"""

    # 6. Transport

    elif any(word in question for word in
             ["bus", "transport", "route", "routes"]):

        return """
=======================================================
               TRANSPORT FACILITIES
=======================================================

JJCET provides transportation facilities
for students and staff.

TRANSPORT INFORMATION
-------------------------------------------------------
- College bus routes
- Bus timings
- Bus pass information
- Transportation facilities

For current routes and timings, visit:

https://jjcet.ac.in/transport/
=======================================================
"""

    # 7. Hostel

    elif any(word in question for word in
             ["hostel", "accommodation", "mess", "room"]):

        return """
=======================================================
                 HOSTEL FACILITIES
=======================================================

JJCET provides hostel accommodation
for students.

HOSTEL INFORMATION
-------------------------------------------------------
- Boys' Hostel
- Girls' Hostel
- Accommodation facilities
- Mess facilities
- Hostel rules
- Fee information

For current hostel details, visit:

https://jjcet.ac.in/hostel/
=======================================================
"""

    # 8. Placement

    elif any(word in question for word in
             ["placement", "placements", "job", "career",
              "interview", "training"]):

        return """
=======================================================
             TRAINING AND PLACEMENT
=======================================================

JJCET has a Training and Placement Department
to support students in their career development.

TRAINING AREAS
-------------------------------------------------------
- Technical Skills
- Communication Skills
- Soft Skills
- Group Discussion
- Interview Preparation
- Career Guidance
- Industry Interaction

For more information, visit:

https://jjcet.ac.in/placements/
=======================================================
"""

    # 9. Examination

    elif any(word in question for word in
             ["exam", "examination", "timetable",
              "semester", "internal", "result"]):

        return """
=======================================================
              EXAMINATION INFORMATION
=======================================================

Students can refer to official college notifications
for examination-related information.

EXAMINATION DETAILS
-------------------------------------------------------
- Examination Timetable
- Semester Examinations
- Internal Assessments
- Examination Notifications
- Results

For the latest examination updates, visit:

https://jjcet.ac.in/
=======================================================
"""

    # 10. Admission

    elif any(word in question for word in
             ["admission", "join", "eligibility",
              "application", "apply"]):

        return """
=======================================================
                ADMISSION INFORMATION
=======================================================

Welcome to JJCET Admissions!

Students can explore information about:

- Available Programmes
- Admission Eligibility
- Application Procedure
- Required Documents
- Admission Notifications

For the latest admission details, visit:

https://jjcet.ac.in/
=======================================================
"""

    # 11. Contact

    elif any(word in question for word in
             ["contact", "phone", "email", "address"]):

        return """
=======================================================
                  COLLEGE CONTACT
=======================================================

Institution:
J.J. College of Engineering and Technology

Location:
Tiruchirappalli, Tamil Nadu, India.

For official contact numbers, email addresses
and directions, visit:

https://jjcet.ac.in/
=======================================================
"""

    # 12. Greetings

    elif any(word in question for word in
             ["hello", "hi", "hey", "good morning",
              "good evening"]):

        return """
=======================================================
                     WELCOME!
=======================================================

Hello! Welcome to JJCET Smart College Assistant.

I can help you with college information,
departments, library, transport, hostel,
placements, examinations and admissions.

What would you like to know today?
=======================================================
"""

    # 13. Unknown Questions

    else:

        return """
=======================================================
              INFORMATION NOT AVAILABLE
=======================================================

Sorry! I could not find a verified answer
in my current knowledge base.

You can ask me about:

- College Information
- Autonomous Status
- NBA Information
- Departments and Courses
- Library
- Transport
- Hostel
- Placement
- Examination
- Admission
- Contact Details

Official Website:
https://jjcet.ac.in/
=======================================================
"""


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

    answer = get_answer(question)

    print("\nBOT:", answer)
