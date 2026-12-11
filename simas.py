"""
EUROBOT – SIMAS
Controller: Raspberry Pi Pico 2
Actuators: 2x ST3215
"""

from servo import Servo
from config import LEFT_SERVO_ID, RIGHT_SERVO_ID


class Simas:

    def __init__(self):
        self.left_servo = Servo(LEFT_SERVO_ID)
        self.right_servo = Servo(RIGHT_SERVO_ID)

    def initialize(self):
        """Initialisiert den Simas."""
        print("Simas initialized")

    def move(self, left_position, right_position):
        """Bewegt beide Servos."""
        self.left_servo.set_position(left_position)
        self.right_servo.set_position(right_position)

    def stop(self):
        """Stoppt die Bewegung."""
        self.left_servo.stop()
        self.right_servo.stop()
