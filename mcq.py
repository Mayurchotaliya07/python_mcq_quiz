print("Hello welcome to the mcq \nwhere 1 correct answer = 1 marks and if you give wrong answer then that questions marks will be 0 ")
marks = 0
questions = [
    {
        "question": "What is the capital of India?",
        "option": ["A) Mumbai", "B) Delhi", "C) Kolkata", "D) Chennai"],
        "answer": "B"
    },
    {
        "question": "Which planet is known as the Red Planet?",
        "option": ["A) Venus", "B) Mars", "C) Jupiter", "D) Saturn"],
        "answer": "B"
    },
    {
        "question": "Who invented the telephone?",
        "option": ["A) Thomas Edison", "B) Alexander Graham Bell", "C) Nikola Tesla", "D) Albert Einstein"],
        "answer": "B"
    },
    {
        "question": "Which gas do humans exhale during breathing?",
        "option": ["A) Oxygen", "B) Nitrogen", "C) Carbon Dioxide", "D) Hydrogen"],
        "answer": "C"
    },
    {
        "question": "What is the largest ocean in the world?",
        "option": ["A) Atlantic Ocean", "B) Indian Ocean", "C) Pacific Ocean", "D) Arctic Ocean"],
        "answer": "C"
    },
    {
        "question": "Which of the following is a Python data type?",
        "option": ["A) String", "B) Character", "C) Float", "D) All of the above"],
        "answer": "D"
    },
    {
        "question": "What does HTML stand for?",
        "option": ["A) Hyperlinks and Text Markup Language", "B) Hyper Text Markup Language", "C) Home Tool Markup Language", "D) Hyper Transfer Markup Language"],
        "answer": "B"
    },
    {
        "question": "Which symbol is used to start a comment in Python?",
        "option": ["A) //", "B) /*", "C) #", "D) --"],
        "answer": "C"
    },
    {
        "question": "Which company developed the Java language?",
        "option": ["A) Microsoft", "B) Sun Microsystems", "C) Google", "D) IBM"],
        "answer": "B"
    },
    {
        "question": "Which tag is used to display images in HTML?",
        "option": ["A) <img>", "B) <image>", "C) <pic>", "D) <photo>"],
        "answer": "A"
    }
]


for char in questions:
    print(char["question"])
    for op in char["option"]:
        print(op)

    while True:
        ans = input("Enter your answer from A/B/C/D: ").upper().strip()
        if ans in ["A","B","C","D"]:
            if ans == char["answer"]:
                print("correct answer")
                marks += 1
                break
            else:
                print("Wrong Answer")
                break
        else:
            print("Enter your answer from the options only")
            
print(f"You get {marks} out of {len(questions)}")
            
    