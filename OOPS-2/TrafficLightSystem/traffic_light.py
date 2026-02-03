import time 
from typing import Dict, List

class TrafficLight:
    def __init__(self, name):
        self.name = name 
        self.current_state = 'RED'
        self.durations = {"GREEN": 5, "YELLOW": 2, "RED": 8}
        self.running = True 

    def set_state(self, state):
        self.current_state = state 
        print(f"{self.name} - Current State: {self.current_state}")

    def run_cycle(self, cycles= 1):
        for _ in range(cycles):
            for state in ["GREEN", "YELLOW", "RED"]:
                self.set_state(state)
                time.sleep(self.durations[state])


class TrafficController:
    def __init__(self):
        self.lights: List[TrafficLight] = []

    def add_light(self, light: TrafficLight):
        self.lights.append(light)

    def run_all(self):
        for light in self.lights:
            print(f"Starting light: {light.name}")
            light.run_cycle(cycles=1)


C = TrafficController()
C.add_light(TrafficLight("Main Street"))
C.add_light(TrafficLight("Pleasant Street"))

C.run_all()



                
