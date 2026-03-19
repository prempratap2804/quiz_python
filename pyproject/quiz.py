import random
import math
import time
import threading

def countdown(time_limit, stop_event):
    while time_limit > 0 and not stop_event.is_set():
        print(f"Time left: {time_limit} sec", end='\r')
        time.sleep(1)
        time_limit -= 1
    if not stop_event.is_set():
        print("\n Time's up!")

def math_quiz():
    
    print(" Welcome to Random Math Quiz with Live Timer!")
    score = 0
    questions = 3
    time_limit = 20  

    for i in range(1, questions + 1):
        operations = ['+', '-', '*', '/', 'sqrt', 'power']
        op = random.choice(operations)

        if op == '+':
            a, b = random.randint(1, 50), random.randint(1, 50)
            question, correct_answer = f"{a} + {b}", a + b
        elif op == '-':
            a, b = random.randint(10, 100), random.randint(1, 50)
            question, correct_answer = f"{a} - {b}", a - b
        elif op == '*':
            a, b = random.randint(2, 20), random.randint(2, 10)
            question, correct_answer = f"{a} * {b}", a * b
        elif op == '/':
            a, b = random.randint(10, 100), random.randint(1, 10)
            question, correct_answer = f"{a} / {b} (2 decimals)", round(a / b, 2)
        elif op == 'sqrt':
            a = random.randint(1, 100)
            question, correct_answer = f"√{a} (2 decimals)", round(math.sqrt(a), 2)
        elif op == 'power':
            a, b = random.randint(2, 5), random.randint(2, 3)
            question, correct_answer = f"{a}^{b}", math.pow(a, b)

        print(f"\nQ{i}: {question}")

        # Timer and input together
        stop_event = threading.Event()
        timer_thread = threading.Thread(target=countdown, args=(time_limit, stop_event))
        timer_thread.start()

        start_time = time.time()
        try:
            user_answer = input("Your answer: ")
            stop_event.set()  # stop timer when user enters answer
            timer_thread.join()
            end_time = time.time()

            if end_time - start_time > time_limit:
                print("❌ Too late! No points.\n")
                continue

            if '.' in user_answer:
                user_answer = float(user_answer)
            else:
                user_answer = int(user_answer)

            if abs(user_answer - correct_answer) < 0.01:
                print("✅ Correct!\n")
                score += 1
            else:
                print(f"❌ Wrong! Correct answer was {correct_answer}\n")
        except ValueError:
            print("❌ Invalid input!\n")

    print(f"\n🎯 Final Score: {score}/{questions}")

math_quiz()