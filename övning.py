lön= 0.01

dagar = 1

arbeta= True
while arbeta == True:
    lön *= 2
    dagar += 1  
    if lön >= 10_000_000:
        arbeta = False

print("det tar", dagar, "dagar att tjäna in 10 miljoner")
