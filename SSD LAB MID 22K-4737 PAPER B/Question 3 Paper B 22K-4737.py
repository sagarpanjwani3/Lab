from abc import ABC, abstractmethod
class Stocks_Class(ABC):
    @abstractmethod
    def observer(self, const_string, stock_name, price: int):
        pass

class Stock(Stocks_Class):
    def __init__(self):
        self.observers = []

    def attach(self, observer):
        self.observers.append(observer)
        print(f"{observer.__class__.__name__} attached")

    def deattach(self, observer):
        self.observers.remove(observer)
        print(f"{observer.__class__.__name__} detached")

    def notify(self, const_string, stock_name, price):
        print(f"Notifying observers about {stock_name} price = {price}")
        for observer in self.observers:
            observer.update(const_string, stock_name, price)

    def observer(self, const_string, stock_name, price):
        print(f"Stock Observer triggered for {stock_name} @ {price}")

class Observer(ABC):
    def __init__(self, stock: Stock):
        self.stock = stock

    @abstractmethod
    def update(self, const_string, stock_name, price):
        pass

class Investor(Observer):
    def update(self, const_string, stock_name, price):
        print(f"Investor {const_string} got update: {stock_name} is now {price}")

class Broker(Observer):
    def update(self, const_string, stock_name, price):
        print(f"Broker {const_string} got update: {stock_name} is now {price}")

class Analytics(Observer):
    def update(self, const_string, stock_name, price):
        print(f"Analytics {const_string} got update: {stock_name} is now {price}")

class BridgePatternDemo:
    @staticmethod
    def main():
        stock = Stock()

        investor = Investor(stock)
        broker = Broker(stock)
        analytics = Analytics(stock)
        
        stock.attach(investor)
        stock.attach(broker)
        stock.attach(analytics)

        stock.notify("Sagar", "PSO", 100)
        stock.notify("Aadarsh", "POB", 200)
        stock.notify("Warun", "Shell", 300)

        stock.deattach(broker)
        stock.notify("Sagar", "PSO", 150)

if __name__ == "__main__":
    BridgePatternDemo.main()
