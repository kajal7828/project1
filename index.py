#Quiz App

questions = [
    {
        "question": "Python kis type ki language hai?",
        "options": ["Compiled", "Interpreted", "Machine", "Assembly"],
        "answer": "Interpreted"
    },
    {
        "question": "Python ko kisne banaya?",
        "options": ["Dennis Ritchie", "Guido van Rossum", "James Gosling", "Bjarne Stroustrup"],
        "answer": "Guido van Rossum"
    },
    {
        "question": "Python ka latest version kya hai? (General)",
        "options": ["2.x", "3.x", "4.x", "1.x"],
        "answer": "3.x"
    }
]

score = 0

print("welcome to pyhton quiz game")
print("---------------------------")

for q in questions:
    print("\n" + q["question"])

    for i, option in enumerate (q["options"], 1):
        print(f"{i}. {option}")

    user_answer = int(input("enter option number: "))

    if q["options"][user_answer - 1] == q["answer"]:
        print("correct answer!")
        score += 1

    else:
        print("wrong answer!")
        print("correct answer is:", q["answer"])

print("\n-------------------------------------")
print("quiz finished")
print("your score:", score, "/", len(questions))

percentage = (score / len(questions)) * 100
print("percentage:", percentage, "%")
