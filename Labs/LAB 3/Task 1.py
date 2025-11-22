from abc import ABC, abstractmethod

class Building(ABC):
    @abstractmethod
    def build(self):
        pass

class Home(Building):
    def build(self):
        print("Home is built.")

class House(Building):
    def build(self):
        print("House is built.")

class Hut(Building):
    def build(self):
        print("Hut is built.")

class BuildingFactory:
    def get_building(self, building_type: str) -> Building:
        if building_type == "Home":
            return Home()
        elif building_type == "House":
            return House()
        elif building_type == "Hut":
            return Hut()
        else:
            return None

class FactoryPatternDemo:
    @staticmethod
    def main():
        factory = BuildingFactory()

        b1 = factory.get_building("Home")
        b1.build()

        b2 = factory.get_building("House")
        b2.build()

        b3 = factory.get_building("Hut")
        b3.build()

if __name__ == "__main__":
    FactoryPatternDemo.main()
