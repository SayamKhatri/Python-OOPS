from vehicle import Vehicle, VehicleType
from parking_spot import ParkingSpot
from ticket import Ticket
from floor import Floor
from typing import List, Dict

class ParkingLot:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance 

    def __init__(self):
        if not ParkingLot._instance:
            return 
        
        self.floors: List[Floor] = []
        self.active_tickets: Dict[str, Ticket] = {}

    def add_floor(self, floor: Floor):
        self.floors.append(floor)

    def park_vehicle(self, vehicle: Vehicle):
        for f in self.floors:
            spot = f.find_available_spots(vehicle)
            if not spot:
                continue 
                
            spot.park_vehicle(vehicle)
            ticket = Ticket(vehicle, spot)
            self.active_tickets[vehicle.get_liscense_number()] = ticket
            print(f'Vehicle parked at {f.floor_number} with {spot.get_spot_id()}')
            return ticket 
        
        print('No available spots')
        return None

    def unpark_vehice(self, vehicle: Vehicle):
        ticket = self.active_tickets.pop(vehicle.get_liscense_number(), None)
        if not ticket:
            return 'No vehicle was parked'
        spot = ticket.get_spot()
        spot.unpark_vehicle()

        return 'Take you vehicle to home mate!'


# Demo 
    
# Create parking
parking = ParkingLot()

# Create Floors
floor1 = Floor(1)
floor2 = Floor(2)
floor3 = Floor(3)

# Create Spots
floor1.add_spot(ParkingSpot('A1', VehicleType.SMALL))
floor1.add_spot(ParkingSpot('A2', VehicleType.MEDUIM))
floor1.add_spot(ParkingSpot('A3', VehicleType.LARGE))

floor2.add_spot(ParkingSpot('B1', VehicleType.MEDUIM))
floor2.add_spot(ParkingSpot('B2', VehicleType.LARGE))

floor3.add_spot(ParkingSpot('C1', VehicleType.SMALL))
floor3.add_spot(ParkingSpot('C2', VehicleType.LARGE))


# Add Floors
parking.add_floor(floor1)
parking.add_floor(floor2)
parking.add_floor(floor3)

# Start parking
parking.park_vehicle(Vehicle('DL12T9406', VehicleType.SMALL))
parking.park_vehicle(Vehicle('DL12T9407', VehicleType.SMALL))
parking.unpark_vehice(Vehicle('DL12T9407', VehicleType.SMALL))
parking.park_vehicle(Vehicle('DL12T9408', VehicleType.SMALL))