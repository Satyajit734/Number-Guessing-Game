actual_number=80
attempts = 0
while True:
    attempts += 1
    guess=int(input("Guess the number:\n"))
    if guess<actual_number:
        print("your guess is too Low")
    elif guess> actual_number:
        print("your guess is too high")
        
    else:
        print(f"you guessed the number in{attempts}attempts")
        break
    print("Thanks for playing ")    

    