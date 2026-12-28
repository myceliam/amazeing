import time
import pygame

WINDOW_WIDTH, WINDOW_HEIGHT = 800, 800

MAZE_WIDTH = 80
MAZE_HEIGHT = 80

# work out block size when brain works

pygame.init()
gameclock = pygame.clock()
gamescreen = pygame.display.set_mode(WINDOW_WIDTH, WINDOW_HEIGHT)



if __name__ == "__main__":
    print(MAZE_HEIGHT, MAZE_WIDTH)
