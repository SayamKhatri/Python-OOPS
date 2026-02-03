import uuid
import threading
from abc import ABC
from typing import List, Dict, Optional

# The system should handle customer information, including name, contact details, and driver's license information.
class User:
    def __init__(self, name: str, contact: str, lisence: str) -> None:
        self.id = uuid.uuid4()
        self.name = name
        self.contact = contact
        self.lisence = lisence


# Each car should have details such as make, model, year, license plate number, and rental price per day.
class Car:
    def __init__(self, make: str, model: str, year: int, license_plate_number: str, price_pd: float) -> None:
        self.id = uuid.uuid4()
        self.make = make 
        self.model = model 
        self.year = year 
        self.license_plate_number = license_plate_number
        self.price_pd = price_pd
        self.is_available = True 

# The system should handle reservations, including creating, modifying, and canceling reservations.
class Reservation:
    def __init__(self, car: Car, user: User, date: str, nd: int, amount: float):
        self.id = uuid.uuid4()
        self.car = car
        self.user = user
        self.date = date
        self.no_of_days = nd
        self.total_amount = car.price_pd * nd
        self.amount_paid = amount
        self.lock = threading.Lock()

    def is_car_available(self):
        return self.car.is_available

    def reserve(self) -> bool:
        with self.lock:
            if not self.car.is_available:
                return False
            if self.amount_paid < self.total_amount:
                return False
            self.car.is_available = False
            return True

    def cancel(self):
        with self.lock:
            self.car.is_available = True

    
class PaymentProcessor(ABC):
    def process_payment(self, reservation: Reservation):
        raise NotImplementedError

class CreditCard(PaymentProcessor):
    def process_payment(self, reservation: Reservation):
        print(
            f"CreditCard payment processed for reservation {reservation.id} "
            f"Amount: {reservation.total_amount}"
        )


class PayPal(PaymentProcessor):
    def process_payment(self, reservation: Reservation):
        print(
            f"PayPal payment processed for reservation {reservation.id} "
            f"Amount: {reservation.total_amount}"
        )

class UpdateReservation:
    def __init__(self, no_of_days: int = None):
        self.no_of_days = no_of_days

# The car rental system should allow customers to browse and reserve available cars for specific dates.
class CarRentalSystem:
    def __init__(self):
        self.cars: Dict[str, Car] = {}
        self.reservations: Dict[str, Reservation] = {}
        self.lock = threading.Lock()

    def add_car(self, car: Car):
        with self.lock:
            self.cars[car.id] = car

    def browse_cars(self):
        return [car for car in self.cars.values() if car.is_available]

    def reserve_car(self, reservation: Reservation, payment_processor: PaymentProcessor) -> bool:
        with self.lock:
            if not reservation.is_car_available():
                return False
            
            # Process payment
            payment_processor.process_payment(reservation)

            # Reserve car
            if reservation.reserve():
                self.reservations[reservation.id] = reservation
                return True

            return False

    def modify_reservation(self, reservation_id: str, update: UpdateReservation) -> bool:
        with self.lock:
            if reservation_id not in self.reservations:
                return False

            reservation = self.reservations[reservation_id]

            if update.no_of_days:
                reservation.no_of_days = update.no_of_days
                reservation.total_amount = (
                    reservation.car.price_pd * update.no_of_days
                )

            return True
        
    





                
