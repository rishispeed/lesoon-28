class Dad:
    def __init__(self,hair_color,aggressive,eye_color):
        self.hair_color=hair_color
        self.aggressive=aggressive
        self.eye_color=eye_color

    def display(self):
        print("Your hair color is:",self.hair_color)
        print("your eye color is:",self.eye_color)
        print("aggressive level is:",self.aggressive)

class Son(Dad):
    def __init__(self,age,name,hair_color,aggressive,eye_color):
        self.age=age
        self.name=name
        Dad.__init__(self,hair_color,aggressive,eye_color)
obj1=Son(7,'Alex',"brown",True,"Blue")
obj1.display()
