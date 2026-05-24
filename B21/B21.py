# B21: Cybersecurity Learning Activity
# Cyber Safety Awareness Quiz

questions = [
    {
        "question": "What should you do if you receive an unknown link?",
        "options": ["A. Click it", "B. Ignore or verify it", "C. Share it"],
        "answer": "B"
    },
    {
        "question": "Which is the safest password?",
        "options": ["A. 123456", "B. myname123", "C. R@j#2025!Safe"],
        "answer": "C"
    },
    {
        "question": "What does 2FA provide?",
        "options": ["A. Extra security", "B. Faster internet", "C. Free storage"],
        "answer": "A"
    },
    {
        "question": "Public Wi-Fi should be avoided for:",
        "options": ["A. Banking", "B. Reading news", "C. Watching videos"],
        "answer": "A"
    }
]

score = 0

print("Cyber Safety Awareness Quiz\n")

for i, q in enumerate(questions):
    print(f"Q{i+1}. {q['question']}")
    for option in q["options"]:
        print(option)

    user_answer = input("Enter your answer (A/B/C): ").upper()

    if user_answer == q["answer"]:
        print("Correct!\n")
        score += 1
    else:
        print("Wrong! Correct answer is:", q["answer"], "\n")

print("Final Score:", score, "/", len(questions))

if score >= 3:
    print("Good job! You have good cyber safety awareness.")
else:
    print("You need more practice in cybersecurity awareness.")