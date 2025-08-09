correctPassword = "secret"
userAttempts = " "
attemptsLeft = 3
while attemptsLeft > 0 and userAttempts != correctPassword:
    userAttempts = input(f"(Enter password) attemps left: {attemptsLeft}: ")
    attemptsLeft -= 1
if userAttempts == correctPassword:
    print("Access Granted!")
else:
    print("Access Denied!")