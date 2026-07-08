import pygame
from pygame.locals import *
import constants

class Minimap:
    def __init__(self):
        self.grid_size = 10
        self.cell_size = 5
        self.width = self.grid_size * self.cell_size
        self.height = self.grid_size * self.cell_size
        self.padding = 10
        pass

    def draw(self, surface, x, y):
        map_x = constants.WIDTH - self.width - self.padding
        map_y = self.padding

        #dark bg
        pygame.draw.rect(surface, pygame.Color(50,50,50), (map_x, map_y, self.width, self.height))

        #1px border
        pygame.draw.rect(surface, pygame.Color(100,100,100), (map_x, map_y, self.width+1, self.height+1), 1)

        for cell in range(constants.WORLD_SIZE):
            line_x = map_x + (cell * self.cell_size)
            pygame.draw.line(surface, (100,100,100), (line_x, map_y), (line_x, map_y + self.height), 1)

            line_y = map_y + (cell * self.cell_size)
            pygame.draw.line(surface, (100,100,100), (map_x, line_y), (map_x + self.width, line_y), 1)

        pygame.draw.rect(surface, pygame.Color(255,100,100), (2 + map_x + x * self.cell_size, 2 + map_y + y * self.cell_size, 2, 2))
