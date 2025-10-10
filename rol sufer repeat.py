
import random
from random import randint



print("roll, sufer, repeat")
print("spel regler: Den som får lika tärningar först vinner. Spelet spelats först till tre. Spelare1 slår tills den får lika tärningar. Slagen räknas. Sen kastar spelare två. Slagen räknas. Den som får minst slag vinner. Om det blir lika ingen får påeng.")




spela1=True
spela2= True

poäng1= 0
poäng2= 0

while poäng1 < 3 and poäng2 < 3:


    spelare1_slag = 0
    spelare2_slag = 0


    slå1 = input("spelare1 tryck enter för att slå tärningarna")

    while spela1 == True:
        
        tärning1 = randint(1,6)
        tärning2 = randint(1,6)
        spelare1_slag += 1
        if tärning1 == tärning2:
            print (tärning1, tärning2)
            print(spelare1_slag)
            spela1 = False



    slå2 = input("spelare2 tryck enter för att slå tärningarna")
    while spela2 == True:
        
        tärning1 = randint(1,6)
        tärning2 = randint(1,6)
        spelare2_slag += 1
        if tärning1 == tärning2:
            print (tärning1, tärning2)
            print(spelare2_slag)
            spela2 = False

    if spelare1_slag > spelare2_slag:
        poäng1 += 1
    elif spelare2_slag < spelare1_slag: 
        poäng2 += 1
    else:
        poäng1 += 0
        poäng2 += 0
    print("poäng spelare 1:", poäng1)
    print("poäng spelare 2:", poäng2)
    if poäng1 == 3:
        print("spelare 1 vinner")
    spela1= True
    spela2= True
    if poäng2 == 3:
        print("spelare 2 vinner")
    



