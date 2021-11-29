from point import Point
import random
import math
from constants import NUM_POINTS


class Individual:

    points = [Point((random.randint(0, 100) / 100), random.randint(0, 360)) for x in range(NUM_POINTS)]

    def __init__(self, points, fitness=-1):
        self.points = points
        self.fitness = fitness

    def __str__(self):
        s = 'Points:   ' + str(len(self.points)) + '\n'
        s += 'fitness:  ' + str(self.fitness)
        s += '\n'
        return s

    def distance(self, point1, point2):
        x1 = point1.radius * math.cos(point1.theta)
        y1 = point1.radius * math.sin(point1.theta)

        x2 = point2.radius * math.cos(point2.theta)
        y2 = point2.radius * math.cos(point2.theta)

        a1 = math.pow((x2 - x1), 2)
        a2 = math.pow((y2 - y1), 2)

        a3 = math.sqrt(a1 + a2)

        return a3

