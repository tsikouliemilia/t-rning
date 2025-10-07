
import random
from random import randint



print("roll, sufer, repeat")
print("spel regler: Den som får lika tärningar först vinner. Spelet spelats först till tre. Spelare1 slår tills den får lika tärningar. Slagen räknas. Sen kastar spelare två. Slagen räknas. Den som får minst slag vinner. Om det blir lika ingen får påeng.")




spela1=True
spela2= True

spelare1_slag = 0
spelare2_slag = 0

while spela1 == True:
    tärning1 = randint(1,6)
    tärning2 = randint(1,6)
    spelare1_slag += 1
    if tärning1 == tärning2:
        print (tärning1, tärning2)
        print(spelare1_slag)
        spela1 = False

while spela2 == True:
    tärning1 = randint(1,6)
    tärning2 = randint(1,6)
    spelare2_slag += 1
    if tärning1 == tärning2:
        print (tärning1, tärning2)
        print(spelare2_slag)
        spela2 = False
