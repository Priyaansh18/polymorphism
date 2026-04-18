class computer:
    def __init__(self):
        self.__maxprice=900

    def sell(self):
        print(f"selling computer at ${self.__maxprice}")

    def setmaxprice(self,price):
        self.__maxprice=price

c=computer()
c.sell()

c.__maxprice=1000
c.sell()

c.__maxprice=1000
c.setmaxprice(1000)
c.sell()

