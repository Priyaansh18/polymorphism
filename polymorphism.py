class cat:
    def __init__(self,name,age):
        self.name=name
        self.age=age

    def info(self):
        print(f"I am a cat. my name is {self.name} and i am {self.age} years old.")

    def make_sound(self):
        print("meow")


class dog:
    def __init__(self,name,age):
        self.name=name
        self.age=age

    def info(self):
        print(f"I am a dog. my name is {self.name} and i am {self.age} years old.")

    def make_sound(self):
        print("bark")

cat1= cat("dodo",9)
dog1= dog("buddy",5)

for animal in (cat1,dog1):
    animal.info()
    animal.make_sound()