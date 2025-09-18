from enum import Enum
from linked_list import MyLinkedList

class WagonType(Enum):
    LOCOMOTIVE = "Lokomotiv"
    PASSENGER_SEAT = "Siddevogn"
    PASSENGER_SLEEPING = "Sengevogn"
    PASSENGER_DINING = "Spisevogn"
    FREIGHT = "Godsvogn"

# Visualiserings-forkortelser
WAGON_SYMBOLS = {
    WagonType.LOCOMOTIVE: "[L]",
    WagonType.PASSENGER_SEAT: "[S]",
    WagonType.PASSENGER_SLEEPING: "[SV]",
    WagonType.PASSENGER_DINING: "[SP]",
    WagonType.FREIGHT: "[G]"
}

class Wagon:
    def __init__(self, wagon_type: WagonType):
        self.type = wagon_type

    def __str__(self):
        return self.type.value

    def __repr__(self):
        return f"Wagon({self.type.value})"

class Train:
    def __init__(self):
        self.wagons = MyLinkedList[Wagon]()

    def add_wagon(self, wagon: Wagon) -> None:
        self.wagons.add(wagon)

    def add_wagon_first(self, wagon: Wagon) -> None:
        self.wagons.add_first(wagon)

    def __str__(self):
        return str(self.wagons)

    def __iter__(self):
        return iter(self.wagons)

    def visualize(self) -> str:
        """Returnerer en grafisk repræsentation af toget"""
        symbols = []
        for wagon in self.wagons:
            symbols.append(WAGON_SYMBOLS[wagon.type])
        return " - ".join(symbols) if symbols else "[Tom tog]"