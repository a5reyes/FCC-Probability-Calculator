import copy
import random

class Hat:
    def __init__(self, **kwargs):
        arr = []
        for key, val in kwargs.items():
            for num in range(val):
                arr.append(key)
        self.contents = arr

    def draw(self, num):
        if len(self.contents) < num:
            sample = self.contents.copy()
            self.contents.clear()
            return sample
        sample = random.sample(self.contents, k=num)
        for ball in sample:
            self.contents.remove(ball)
        return sample

def experiment(hat, expected_balls, num_balls_drawn, num_experiments):
    count = 0
    m = 0
    for _ in range(num_experiments):
        hat_copy = copy.deepcopy(hat)
        res = hat_copy.draw(num_balls_drawn)
        for ball in expected_balls:
            if res.count(ball) >= expected_balls[ball]:
                count += 1
        if count == len(expected_balls):
            m += 1
        count = 0

    return m / num_experiments

    
"""
hat = Hat(black=6, red=4, green=3)
probability = experiment(hat=hat,
                  expected_balls={'red':2,'green':1},
                  num_balls_drawn=5,
                  num_experiments=2000)
print(probability)
"""
