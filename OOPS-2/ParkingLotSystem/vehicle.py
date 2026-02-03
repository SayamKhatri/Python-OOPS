from abc import ABC, abstractmethod
from enum import Enum 

class VehicleType(Enum):
    SMALL = "SMALL"
    MEDUIM = "MEDUIM"
    LARGE = "LARGE"

class Vehicle(ABC):
    def __init__(self, liscense_number: str, vehicle_size: VehicleType):
        self.liscense_number = liscense_number
        self.vehicle_size = vehicle_size

    def get_liscense_number(self) -> str:
        return self.liscense_number 
    
    def get_size(self) -> VehicleType:
        return self.vehicle_size

class Car(Vehicle):
    def __init__(self, liscence_number: str):
        super().__init__(liscence_number, VehicleType.MEDUIM)

class Bike(Vehicle):
    def __init__(self, liscense_number: str):
        super().__init__(liscense_number, VehicleType.SMALL)

class Truck(Vehicle):
    def __init__(self, liscense_number: str):
        super().__init__(liscense_number, VehicleType.LARGE)