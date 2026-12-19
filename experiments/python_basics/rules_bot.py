"""Day 3 rule-based chatbot (learning version).

Same idea as chatbot_logic.py, kept tiny on purpose:
lowercase the question, check keyword lists with if/elif/else,
return a fixed approved answer. Unknown -> honest fallback.

Run interactively:  python experiments/python_basics/rules_bot.py
(type 'bye' to exit)
"""


def get_answer(question):
    question = question.lower().strip()

    if any(word in question for word in ["library", "book", "books"]):
        return ("The JJCET Central Library offers book borrowing and returning, "
                "renewal, reference services, digital resources and journals. "
                "For working hours visit https://jjcet.ac.in/")
    elif any(word in question for word in ["bus", "transport", "route"]):
        return ("JJCET provides college bus routes, timings and bus pass "
                "information. Contact the transport department or see "
                "https://jjcet.ac.in/")
    elif any(word in question for word in ["hostel", "mess", "room"]):
        return ("JJCET provides boys' and girls' hostel accommodation with mess "
                "facilities. For rules and fees contact the hostel office.")
    elif any(word in question for word in ["hello", "hi", "hey"]):
        return "Hello! Ask me about the library, bus or hostel."
    else:
        return ("Sorry, that information is not available in my knowledge base. "
                "Try library, bus or hostel, or visit https://jjcet.ac.in/")


def main():
    print("Simple rules bot — type 'bye' to exit.")
    while True:
        question = input("\nAsk your question: ")
        if question.lower().strip() == "bye":
            print("Thank you! Have a great day.")
            break
        print("BOT:", get_answer(question))


if __name__ == "__main__":
    main()
