print("Welcome to my boating quiz!")

playing = input("Do you want to play? ")


if playing.lower() != "yes":
   quit()

print("Okay! Let's play")
score = 0
answer = input("What is the right side of the boat called? ")
if answer.lower() == "starboard":
   print("Correct!")
   score +=1
else:
   print("Incorrect!")

answer = input("What is the left side of a boat called? ")
if answer.lower() == "port":
   print("Correct!")
   score +=1
else:
    print("Incorrect!")

answer = input("What is the saying for returning to port? ")
if answer.lower() == "red right returning":
   print("")
   score+=1
else:
   print("Incorrect!")

answer = input("Last thing you do when you leave to boat? ")
if answer.lower() == "make sure the power is off":
   print("Correct!")
   score+=1
else:
   print("Incorrect!")

print("You got "+ str((score/4) * 100)  + "%")