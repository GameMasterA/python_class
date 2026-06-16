#simple intrest
def simple_intrest():
    principle=int(input("Enter Your Principle: "))
    rate=int(input("Enter Your Rate: "))
    time=int(input("Enter Your Time: "))
    intrest=(principle*rate*time)/100
    print("Your Simple Intrest is: ", intrest)

simple_intrest()