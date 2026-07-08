import sys
import animated_grass

import constants

import pygame
from pygame.locals import *
import minimap

pygame.init()
vec = pygame.math.Vector2
 
FPS = 60
 
FramesPerSec = pygame.time.Clock()
displaysurface = pygame.display.set_mode((constants.WIDTH, constants.HEIGHT), pygame.RESIZABLE | pygame.SCALED)
pygame.display.set_caption("Game")

GRASS = animated_grass.AnimatedGrass()
MINIMAP = minimap.Minimap()

sprite_group = pygame.sprite.Group()
sprite_group.add(GRASS)

while True:
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()
     
    displaysurface.fill((0,0,0))
 
    sprite_group.draw(displaysurface)

    for sprite in sprite_group:
        if hasattr(sprite, 'update'):
            sprite.update()

    MINIMAP.draw(displaysurface, GRASS.current_position.x, GRASS.current_position.y)
    pygame.display.update()
    FramesPerSec.tick(FPS)