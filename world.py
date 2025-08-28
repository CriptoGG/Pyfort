import random
import math

# Tile types
TILE_TYPE_AIR = 0
TILE_TYPE_SOIL = 1
TILE_TYPE_STONE = 2

class PerlinNoise:
    def __init__(self, seed=None):
        if seed is None:
            seed = random.randint(0, 255)
        self.p = list(range(256))
        random.seed(seed)
        random.shuffle(self.p)
        self.p += self.p

    def _fade(self, t):
        return t * t * t * (t * (t * 6 - 15) + 10)

    def _lerp(self, a, b, x):
        return a + x * (b - a)

    def _grad(self, hash, x, y, z):
        h = hash & 15
        u = x if h < 8 else y
        v = y if h < 4 else x if h in (12, 14) else z
        return (u if (h & 1) == 0 else -u) + (v if (h & 2) == 0 else -v)

    def noise(self, x, y, z=0):
        X = int(math.floor(x)) & 255
        Y = int(math.floor(y)) & 255
        Z = int(math.floor(z)) & 255

        x -= math.floor(x)
        y -= math.floor(y)
        z -= math.floor(z)

        u = self._fade(x)
        v = self._fade(y)
        w = self._fade(z)

        A = self.p[X] + Y
        AA = self.p[A] + Z
        AB = self.p[A + 1] + Z
        B = self.p[X + 1] + Y
        BA = self.p[B] + Z
        BB = self.p[B + 1] + Z

        return self._lerp(w, self._lerp(v, self._lerp(u, self._grad(self.p[AA], x, y, z),
                                               self._grad(self.p[BA], x - 1, y, z)),
                                       self._lerp(u, self._grad(self.p[AB], x, y - 1, z),
                                               self._grad(self.p[BB], x - 1, y - 1, z))),
                       self._lerp(v, self._lerp(u, self._grad(self.p[AA + 1], x, y, z - 1),
                                               self._grad(self.p[BA + 1], x - 1, y, z - 1)),
                                       self._lerp(u, self._grad(self.p[AB + 1], x, y - 1, z - 1),
                                               self._grad(self.p[BB + 1], x - 1, y - 1, z - 1))))


class World:
    def __init__(self, width, height, seed=None):
        self.width = width
        self.height = height
        self.tiles = self._generate_world(seed)

    def _generate_world(self, seed):
        noise = PerlinNoise(seed)
        tiles = [[TILE_TYPE_AIR for _ in range(self.width)] for _ in range(self.height)]

        for y in range(self.height):
            for x in range(self.width):
                # Using 2D noise
                noise_val = noise.noise(x * 0.1, y * 0.1)

                # Simple thresholding for tile types
                if noise_val > 0.3:
                    tiles[y][x] = TILE_TYPE_STONE
                elif noise_val > 0.1:
                    tiles[y][x] = TILE_TYPE_SOIL
                else:
                    tiles[y][x] = TILE_TYPE_AIR
        return tiles
