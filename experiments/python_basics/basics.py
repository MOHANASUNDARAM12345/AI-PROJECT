"""Day 3 basics: variables, data types, lists, loops and if/else.

Run:  python experiments/python_basics/basics.py
This is a small learning script; the real chatbot lives in
chatbot_logic.py (web) and app.py (terminal).
"""


def main():
    # Variables and data types
    student_name = "mohan"          # str (text)
    study_hours = [1, 0, 2, 1, 0, 3]  # list of int
    is_student = True               # bool

    print("Name (str):", student_name.title())
    print("Is student (bool):", is_student)
    print("Total study hours (list sum):", sum(study_hours))

    # if / else
    if study_hours[0] > 0:
        print("Monday: study planned")
    else:
        print("Monday: no study planned")

    # Loop over a list
    topics = ["library", "bus", "hostel"]
    for topic in topics:
        print("Topic:", topic)


if __name__ == "__main__":
    main()
