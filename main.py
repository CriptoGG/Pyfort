import pygame
from world import World
from dwarf import Dwarf
from renderer import Renderer
from camera import Camera

# Screen dimensions
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
TILE_SIZE = 10

# World dimensions
WORLD_WIDTH = 100
WORLD_HEIGHT = 100

# Camera speed
CAMERA_SPEED = 10

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Dwarf Fortress Clone")

    # Create the world
    world = World(WORLD_WIDTH, WORLD_HEIGHT)

    # Create dwarves
    dwarves = [Dwarf("Gimli", 50, 50), Dwarf("Balin", 52, 52)]

    # Create the camera
    camera = Camera(SCREEN_WIDTH, SCREEN_HEIGHT)

    # Create the renderer
    renderer = Renderer(screen, world, TILE_SIZE, camera)

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # Handle camera movement
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            camera.move(-CAMERA_SPEED, 0)
        if keys[pygame.K_RIGHT]:
            camera.move(CAMERA_SPEED, 0)
        if keys[pygame.K_UP]:
            camera.move(0, -CAMERA_SPEED)
        if keys[pygame.K_DOWN]:
            camera.move(0, CAMERA_SPEED)

        # Update dwarves
        for dwarf in dwarves:
            dwarf.update(world)

        # Draw everything
        renderer.draw()
        renderer.draw_dwarves(dwarves)

        pygame.display.flip()

    pygame.quit()

if __name__ == "__main__":
    main()
