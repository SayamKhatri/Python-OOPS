from parking_spot import ParkingSpot
from typing import List, Dict, Optional
from vehicle import Vehicle
from collections import defaultdict
from vehicle import VehicleType

class Floor:
    def __init__(self, floor_number: int):
        self.floor_number = floor_number
        self.spots: Dict[str, ParkingSpot] = {}

    def add_spot(self, spot: ParkingSpot):
        self.spots[spot.get_spot_id()] = spot 

    def find_available_spots(self, vehicle: Vehicle) -> Optional[ParkingSpot]:
        available_spots = []
        for s in self.spots.values():
            if (not s.is_occupied()) and s.can_fit_vehicle(vehicle):
                available_spots.append(s)

        if available_spots:
            available_spots.sort(key=lambda x:x.get_spot_size().value)
            return available_spots[0]
        return None 
    
    def availibility(self):
        print(f'Floor number {self.floor_number} availibility is:')
        available_spots = defaultdict(int)

        for spot in self.spots.values():
            if not spot.is_occupied():
                available_spots[spot.get_spot_size()] += 1

        for size in VehicleType:
            print(f'{size}: {available_spots[size]}')




