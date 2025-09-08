#showing randint is not safe
#lattice attack

import random

class ProduceRandomK:
    def __init__(self):
        pass

    def produce_random_k(self):
        random.seed(12345)
        k1 = random.randint(1, 1000000)
        k2 = random.randint(1, 1000000)
        k3 = random.randint(1, 1000000)
        print("Random k values:")
        print(k1, k2, k3)
        return k1, k2, k3
