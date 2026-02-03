from vehicle import VehicleType
from vehicle import Vehicle

class ParkingSpot:
    def __init__(self, spot_id: str, size: VehicleType):
        self.spot_id = spot_id
        self.spot_size = size
        self.occupied = False 
        self.vehicle = None 

    def get_spot_id(self) -> str:
        return self.spot_id
    
    def get_spot_size(self) -> str:
        return self.spot_size
    
    def is_occupied(self) -> bool:
        return self.occupied
    
    def park_vehicle(self, vehicle: Vehicle):
        self.occupied = True 
        self.vehicle = Vehicle 

    def unpark_vehicle(self):
        self.occupied = False 
        self.vehicle = None

    def can_fit_vehicle(self, vehicle: Vehicle) -> bool:
        if self.occupied:
            return False 
        
        if vehicle.get_size() == VehicleType.SMALL:
            return self.spot_size == VehicleType.SMALL
        
        elif vehicle.get_size() == VehicleType.MEDUIM:
            return self.spot_size == VehicleType.MEDUIM
        
        elif vehicle.get_size() == VehicleType.LARGE:
            return self.spot_size == VehicleType.LARGE
        else: 
            return False




        