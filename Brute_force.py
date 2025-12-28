def hint():
    print("pa_ _wo__12_")

def hint2():
    print("passw_rd123")

password = "password123"
attempts = 0

while True:
    guess = input("Guess the password you fags: ")
    attempts += 1

    if guess == password:
        print(f"You finally got it nigger wow only took u {attempts} attempts")
        break

    print("Nope try again nigger!: ")

    if attempts == 5:
        user_hint = ""
        while user_hint not in ["yes", "no"]:
            user_hint = input("Would you like a hint? YES/NO: ").lower()
            if user_hint not in ["yes", "no"]:
                print("Please type YES or NO")
        if user_hint == "yes":
            hint()

    if attempts == 10:
        user_hint2 = ""
        while user_hint2 not in ["yes", "no"]:
            user_hint2 = input("Would you like another hint (EASIER)? YES/NO: ").lower()
            if user_hint2 not in ["yes", "no"]:
                print("Please type YES or NO")
        if user_hint2 == "yes":
            hint2()
