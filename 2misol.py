talabalar=[("Ali",85),("Vali",92),("Aziza",78)]
yigindi=0
soni=0
eng_yuqori=talabalar[0]
for talaba,ball in talabalar:
    print(talaba,ball)
    yigindi=yigindi+ball
    soni=soni+1
    if ball>eng_yuqori[1]:
        eng_yuqori=(talaba,ball)
ortacha=yigindi/soni
print("Eng yuqori ball:",eng_yuqori[0],eng_yuqori[1])
print("O'rtacha ball:",ortacha)