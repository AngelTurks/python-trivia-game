import random

questions = {
    "What is the capital of France?": "Paris",
    "What is the largest planet in our solar system?": "Jupiter",
    "Who wrote the play 'Romeo and Juliet'?": "William Shakespeare",
    "What is the chemical symbol for water?": "H2O",
    "What is the tallest mountain in the world?": "Mount Everest",
    "Who painted the Mona Lisa?": "Leonardo da Vinci",
    "What is the smallest country in the world?": "Vatican City",
    "What is the currency of Japan?": "Yen",
    "Who is the author of the Harry Potter series?": "J.K. Rowling",
}


def trivia_game():
    questions_list = list(questions.keys())
    total_questions = 5
    score = 0

    selected_questions = random.sample(questions_list, total_questions)
    for idx, question in enumerate(selected_questions):
        print(f"{idx + 1}.{question}")
        user_answer = input("Your answer: ").lower().strip()
        correct_answer = questions[question]
        if user_answer == correct_answer.lower():
            print("Correct!\n")
            score += 1
        else:
            print(f"Wrong! The correct answer is: {correct_answer}.\n")
    print(f'Your final score is: {score}/{total_questions}')
    
    
trivia_game()
