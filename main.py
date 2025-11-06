class Market:
    def __init__(self,market_brand):
        self.market_brand=market_brand

    def company(self):
        print(f"Market company: {self.market_brand} ")

class Human:
    def __init__(self,name,market):
        self.name=name
        self.market=market

    def go_somewhere(self):
        print(f"{self.name} is going to market called {self.market.market_brand}")
        self.market.company()

market_company=Market("Bravo market.")
person=Human("Nicatus",market_company)

person.go_somewhere()