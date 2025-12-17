import random


while True:
    user_input  = input("Skriv ett tal: ")

    if user_input.isdigit():
        print("tack du skrev ett tal!")
        break
    else:
        print("du måste skriva ett tal! försök igen!")
        continue




print("Väkommen till högre eller lägre!")
print("Tror du att nästa tal kommer vara högre eller lägre? Talen är mellan 1-13! Skriv h för högre och l för lägre(Om du inte vill spela mer kan du avsluta programmet med 'q' ")
the_number = random.randint(1,13)


while True:
    print("Ditt tal är",the_number,"")
    guess = input("blir nästa tal högre(h) eller lägre(l):")

    if guess == "q":
     break

    next_number = random.randint(1,13)

    if guess =="h" and next_number > the_number:
       print("Rätt bra gjort")
       the_number = next_number

    elif guess =="l" and next_number < the_number:
       print("Rätt bra gjort")
       the_number = next_number
    else:
     print("FEL!")
     break


word = "JohanÄrCool123"

print(word[:11])


word = "väldigtlångtord"

if len(word) > 10:
   print(word[:10] + "...")
else:
    print(word)