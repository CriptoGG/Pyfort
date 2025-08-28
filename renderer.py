import pygame
from world import TILE_TYPE_AIR, TILE_TYPE_SOIL, TILE_TYPE_STONE

# Colors
COLOR_AIR = (135, 206, 235)  # Sky blue
COLOR_SOIL = (139, 69, 19)   # Brown
COLOR_STONE = (128, 128, 128) # Grey
COLOR_DWARF = (255, 0, 0)     # Red

class Renderer:
    def __init__(self, screen, world, tile_size, camera):
        self.screen = screen
        self.world = world
        self.tile_size = tile_size
        self.camera = camera

    def draw(self):
        self.screen.fill(COLOR_AIR)
        for y in range(self.world.height):
            for x in range(self.world.width):
                tile = self.world.tiles[y][x]
                rect = pygame.Rect(x * self.tile_size, y * self.tile_size, self.tile_size, self.tile_size)

                # Apply camera offset
                visible_rect = self.camera.apply(rect)

                if self.screen.get_rect().colliderect(visible_rect):
                    if tile == TILE_TYPE_SOIL:
                        pygame.draw.rect(self.screen, COLOR_SOIL, visible_rect)
                    elif tile == TILE_TYPE_STONE:
                        pygame.draw.rect(self.screen, COLOR_STONE, visible_rect)

    def draw_dwarves(self, dwarves):
        for dwarf in dwarves:
            rect = pygame.Rect(dwarf.x * self.tile_size, dwarf.y * self.tile_size, self.tile_size, self.tile_size)

            # Apply camera offset
            visible_rect = self.camera.apply(rect)

            if self.screen.get_rect().colliderect(visible_rect):
                pygame.draw.rect(self.screen, COLOR_DWARF, visible_rect)
