import random

questions = [
  {
    "id": 1,
    "question": "Which planet is known as the Red Planet?",
    "options": ["Venus", "Mars", "Jupiter", "Mercury"],
    "answer": 2
  },
  {
    "id": 2,
    "question": "What is the boiling point of water at standard atmospheric pressure?",
    "options": ["50°C", "90°C", "100°C", "120°C"],
    "answer": 3
  },
  {
    "id": 3,
    "question": "Which is the largest continent in the world?",
    "options": ["Africa", "Asia", "Europe", "Antarctica"],
    "answer": 2
  },
  {
    "id": 4,
    "question": "Who invented the telephone?",
    "options": ["Thomas Edison", "Nikola Tesla", "Alexander Graham Bell", "Guglielmo Marconi"],
    "answer": 3
  },
  {
    "id": 5,
    "question": "Which is the smallest unit of life?",
    "options": ["Tissue", "Cell", "Organ", "Organ system"],
    "answer": 2
  },
  {
    "id": 6,
    "question": "Which gas do humans primarily inhale for respiration?",
    "options": ["Carbon dioxide", "Nitrogen", "Oxygen", "Hydrogen"],
    "answer": 3
  },
  {
    "id": 7,
    "question": "Which is the closest planet to the Sun?",
    "options": ["Venus", "Mercury", "Earth", "Mars"],
    "answer": 2
  },
  {
    "id": 8,
    "question": "How many days are there in a leap year?",
    "options": ["364", "365", "366", "367"],
    "answer": 3
  },
  {
    "id": 9,
    "question": "What is the chemical formula of water?",
    "options": ["CO₂", "H₂O", "O₂", "NaCl"],
    "answer": 2
  },
  {
    "id": 10,
    "question": "Which is the tallest mountain in the world above sea level?",
    "options": ["K2", "Kangchenjunga", "Mount Everest", "Lhotse"],
    "answer": 3
  }
]



print("Welcome to Quizly")
print("The Quiz will have  10 Questions in Total!")

#random_questions=random.choice(questions)

def game_core():
    score = 0
    for q in questions:
        print(q["question"])
        for index , option in enumerate(q["options"]):
           print(f"{index +1}.",option)
        user_input=int(input("Enter the correct Answer-:"))
        if user_input==q["answer"]:
          score+=1

        else:
            print("Wrong! Current Score:", score)
    print("You current Score is:",score)
game_core()

play_again=True
while play_again:
    playAgain=input("Do you want to Play again? Type 'Y' for YES and 'N' for No ")
    if playAgain=='Y':
        print("Welcome to Quizly")
        print("The Quiz will have  10 Questions in Total!")
        game_core()
    else:
        play_again=False
        print("Thank You! See you in next project")



















