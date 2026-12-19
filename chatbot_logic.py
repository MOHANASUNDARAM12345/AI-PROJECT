
# =====================================================
# JJCET SMART COLLEGE ASSISTANT
# WEBSITE CHATBOT KNOWLEDGE BASE
# =====================================================

def get_answer(question):

    question = question.lower().strip()

    # Priority 1 precedence: a specific topic (contact, library, bus,
    # hostel, ...) must win over the generic College branch below.
    # e.g. "college phone number" -> Contact, not the college profile;
    #      "JJCET library timings" -> Library, not the college profile.
    specific_topic_words = [
        "contact", "phone", "email", "address", "telephone",
        "library", "book", "books", "reading",
        "bus", "transport", "route", "routes",
        "hostel", "accommodation", "mess", "room",
        "placement", "placements", "job", "career", "interview", "training",
        "exam", "examination", "timetable", "semester", "internal", "result",
        "admission", "join", "eligibility", "application", "apply",
        "department", "departments", "course", "courses",
        "autonomous", "nba",
    ]
    is_specific_topic = any(word in question for word in specific_topic_words)

    # 1. College Information (generic only — specifics take precedence)
    if any(word in question for word in
           ["college", "jjcet", "about college", "about jjcet"]) \
            and not is_specific_topic:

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

For more information, visit:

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
is an autonomous institution.

Autonomous status provides an institution with
academic flexibility under applicable university
and regulatory guidelines.

For academic regulations and curriculum details,
visit:

https://jjcet.ac.in/
=======================================================
"""

    # 3. NBA Information
    elif "nba" in question:

        return """
=======================================================
                  NBA INFORMATION
=======================================================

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

        # Specific details (hours, fines) are NOT in the approved FAQ,
        # so answer honestly instead of returning generic library text.
        specific_details = [
            "sunday", "saturday", "hour", "hours", "timing", "timings",
            "open", "close", "closing", "when does", "when is",
            "fine", "fines", "fee", "fees", "overdue", "penalty",
        ]
        if any(detail in question for detail in specific_details):
            return """
=======================================================
        LIBRARY DETAILS NOT AVAILABLE
=======================================================

I don't have verified information about library opening hours,
Sunday timings or late-book fines in my knowledge base, so I
won't guess them.

For current working hours and library rules, visit:
https://jjcet.ac.in/

What I can confirm: book borrowing and returning, book renewal,
reference services, digital learning resources, journals and
e-resources.
=======================================================
"""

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
visit:

https://jjcet.ac.in/
=======================================================
"""

    # 6. Transport and Bus Pass
    elif any(word in question for word in
             ["bus", "transport", "route", "routes"]):

        # Exact timings/schedules are NOT in the approved FAQ.
        if any(detail in question for detail in
               ["timing", "timings", "schedule", "time table", "timetable"]):
            return """
=======================================================
        TRANSPORT DETAILS NOT AVAILABLE
=======================================================

I don't have verified information about exact bus timings or
schedules in my knowledge base, so I won't guess them.

For current routes, timings and bus pass details, contact
the college transport department.

Official Website:
https://jjcet.ac.in/
=======================================================
"""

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

For current routes, timings and bus pass details,
contact the college transport department.

Official Website:
https://jjcet.ac.in/
=======================================================
"""

    # 7. Hostel
    elif any(word in question for word in
             ["hostel", "accommodation", "mess", "room"]):

        # Exact fees are NOT in the approved FAQ.
        if any(detail in question for detail in
               ["fee", "fees", "cost", "price", "charge", "charges", "rent"]):
            return """
=======================================================
          HOSTEL FEE NOT AVAILABLE
=======================================================

I don't have verified information about hostel fees in my
knowledge base, so I won't guess them.

For current hostel details and fee information, contact
the college hostel office.

Website:
https://jjcet.ac.in/
=======================================================
"""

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

For current hostel details, contact the college
hostel office.

Website:
https://jjcet.ac.in/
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

https://jjcet.ac.in/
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
