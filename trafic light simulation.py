from enum import Enum
from dataclasses import dataclass
import time
import threading
from typing import Dict


# Enum for Traffic Light States
class LightState(Enum):
    RED = "🔴 RED"
    YELLOW = "🟡 YELLOW"
    GREEN = "🟢 GREEN"


# Dataclass for Timing Configuration
@dataclass
class TimingConfig:
    red: int
    yellow: int
    green: int


class TrafficLight:
    def __init__(self, location: str, timing: TimingConfig):
        self.location = location
        self.timing = timing
        self.current_state = LightState.RED
        self.running = False
        self.lock = threading.Lock()

    def change_state(self):
        """State machine logic for changing traffic light"""
        if self.current_state == LightState.RED:
            self.current_state = LightState.GREEN
        elif self.current_state == LightState.GREEN:
            self.current_state = LightState.YELLOW
        elif self.current_state == LightState.YELLOW:
            self.current_state = LightState.RED

    def get_duration(self) -> int:
        """Return duration based on current state"""
        return {
            LightState.RED: self.timing.red,
            LightState.YELLOW: self.timing.yellow,
            LightState.GREEN: self.timing.green
        }[self.current_state]

    def start(self):
        """Start traffic light simulation"""
        self.running = True
        while self.running:
            with self.lock:
                print(f"[{self.location}] {self.current_state.value}")
                duration = self.get_duration()

            time.sleep(duration)
            self.change_state()

    def stop(self):
        self.running = False


# Smart Intersection Controller
class IntersectionController:
    def __init__(self):
        self.lights: Dict[str, TrafficLight] = {}

    def add_light(self, light: TrafficLight):
        self.lights[light.location] = light

    def start_all(self):
        for light in self.lights.values():
            thread = threading.Thread(target=light.start)
            thread.daemon = True
            thread.start()

    def stop_all(self):
        for light in self.lights.values():
            light.stop()


# Main Execution
if __name__ == "__main__":

    timing = TimingConfig(red=5, yellow=2, green=4)

    light1 = TrafficLight("North-South", timing)
    light2 = TrafficLight("East-West", timing)

    controller = IntersectionController()
    controller.add_light(light1)
    controller.add_light(light2)

    controller.start_all()

    # Run simulation for 30 seconds
    time.sleep(30)
    controller.stop_all()

    print("\n🚦 Traffic Simulation Ended")