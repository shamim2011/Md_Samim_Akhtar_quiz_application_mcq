questions = ("What is the name of the capital city of INDIA?: ",
                       "How many letters are there in the English alphabet?:",
                       "What is the most abundant gas in Earth's atmosphere?: ",
                       "How many bones are in the human body?: ",
                       "How many days are there in a week?: ",)

options = (("A. Dehli", "B. kolkata", "C. Chennai", "D. Bhopal"),
                   ("A. 24", "B. 26", "C. 25", "D. 30"),
                   ("A. Nitrogen", "B. Oxygen", "C. Carbon-Dioxide", "D. Hydrogen"),
                   ("A. 206", "B. 207", "C. 208", "D. 209"),
                   ("A. 5", "B. 3", "C. 7", "D. 30"))                   # Two Dimentional tuple

answers = ("C", "D", "A", "A", "B")     # tuple of correct answer
guesses = []
score = 0
question_num = 0

for question in questions:
    print("----------------------")
    print(question)
    for option in options[question_num]:
        print(option)

    guess = input("Enter (A, B, C, D): ").upper()   # if user enter lower case it converts as a upper case
    guesses.append(guess)
    if guess == answers[question_num]:
        score += 1
        print("CORRECT!")
    else:
        print("INCORRECT!")
        print(f"{answers[question_num]} is the correct answer")
    question_num += 1

print("----------------------")
print("       RESULTS        ")
print("----------------------")

print("answers: ", end="")
for answer in answers:
    print(answer, end=" ")
print()

print("guesses: ", end="")
for guess in guesses:
    print(guess, end=" ")
print()

score = int(score / len(questions) * 100)
print(f"Your score is: {score}%")
