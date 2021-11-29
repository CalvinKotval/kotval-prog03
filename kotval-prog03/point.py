from constants import R_FACTOR, T_FACTOR
import random


class Point:

    def __init__(self, radius=(random.randint(0, 100) / 100), theta=random.randint(0, 360)):
        self.radius = radius
        self.theta = theta

    def __str__(self):
        s = 'Radius: ' + str(self.radius) + '\n'
        s += 'Theta:  ' + str(self.theta)
        s += '\n'
        return s

    def mutate(self, rFact=R_FACTOR, tFact=T_FACTOR):
        delta_value1 = random.randint(-99, 100)
        delta_value1 = delta_value1 / 100

        delta_value2 = random.randint(-99, 100)
        delta_value2 = delta_value2 / 100

        self.radius = self.radius + delta_value1
        self.theta = self.theta + delta_value2
