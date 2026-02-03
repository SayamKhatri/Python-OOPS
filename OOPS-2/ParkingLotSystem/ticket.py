from vehicle import Vehicle
from parking_spot import ParkingSpot
import uuid

class Ticket:
    def __init__(self, vehicle: Vehicle, spot: ParkingSpot):
        self.ticket_id = str(uuid.uuid4)
        self.vehicle = vehicle
        self.spot = spot


    def get_ticket_id(self):
        return self.ticket_id
    
    def get_vehicle(self) -> Vehicle:
        return self.vehicle
    
    def get_spot(self) -> ParkingSpot:
        return self.spot
    
