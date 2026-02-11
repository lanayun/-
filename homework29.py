
class BMW():
    def speed(self):
        speed = 250
        print("the BMW can go by ",speed," km per hour speed")
    def color(self):
        color = "gray"
        print(f"The color is {color}")

class Lamborgini():
    def speed(self):
        speed = 221
        print("the lamborgini can go by ",speed," km per hour speed")
    def color(self):
        color = "yellow"
        print(f"The color is {color}")

bmw = BMW()

lam = Lamborgini()
for c in (bmw,lam):
    c.color()
    c.speed()
    print()