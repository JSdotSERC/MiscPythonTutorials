# multiplicationquiz.py
import random 

#print(random.randint(0,9))
correct_answers = 0
number_of_questions = 10
question_number = 1
#print(question)

for question_no in range(number_of_questions):
    num1 = random.randint(0,9)
    num2 = random.randint(0,9)
    correct_answer = num1*num2
    question = print(f"{question_number}.What is {num1} x {num2}?")
    input_answer = input("Answer: ")
    try:
        input_answer = int(input_answer)
    except:
        print("Please enter a whole number!")
        continue
    if input_answer == correct_answer:
        print("Correct!")
    #elif:
    #    while input_answer != correct_answer
    question_number += 1
    question_no += 1
    correct_answers += 1
    if question_no == 10:
        break

print(f"""Thanks for playing!
      
You scored {correct_answers}/10!""")