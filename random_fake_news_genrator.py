# import module
import random
# created set 
subjects=["Virat Khohli","P M Modi","Rahul Gandhi","Sallu Bhai","Priyanka Chopra","Tun-Tun-Mausi"]
Actions=["eat samosa","play cricket"," celebrated","played hide and sike","Broke India gate"]
Place_or_things=["At the football ground","Broke Chaina Wall", "in jungle" ,"in mumbai local"]
# random choice
while True:
  subject=random.choice(subjects)
  Action=random.choice(Actions)
  Place_or_thing=random.choice(Place_or_things)
# format string
  headline=(f"BREKING NEWS: {subject} {Action} {Place_or_thing}")
  print(headline)
  user_input=input("Do you want another headline (yes/no)\n").strip().lower()
  if user_input=="no":
    break
print("Thank You !")

