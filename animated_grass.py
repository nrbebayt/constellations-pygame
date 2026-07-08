import pygame
from pygame.locals import *

import constants
vec = pygame.math.Vector2

class AnimatedGrass(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.sprites = [
            pygame.image.load("assets/images/grass1.png").convert_alpha(),
            pygame.image.load("assets/images/grass2.png").convert_alpha(),
            pygame.image.load("assets/images/grass3.png").convert_alpha(),
            pygame.image.load("assets/images/grass4.png").convert_alpha()
        ]

        self.current_position = vec(0,9)
        self.destination_position = (0,9)
        self.x = 0
        self.y = 9
        
        self.current_sprite_index = 0
        self.image = self.sprites[self.current_sprite_index]
        self.rect = self.image.get_rect()
        self.is_animating = False
        self.max_loop_count = 2
        self.current_loop = 0
        self.reverse = False
        
        self.animation_speed = 0.15
        
    def update(self):
        self.handle_input()

        if self.is_animating == True:
            self.current_sprite_index += self.animation_speed
        
        if self.current_sprite_index >= len(self.sprites):
            self.current_sprite_index = 0
            self.current_loop+=1
            
            if self.current_loop >= self.max_loop_count: 
                self.is_animating = False
                self.current_loop = 0
    
        if self.reverse:
            actual_index = len(self.sprites) - 1 - int(self.current_sprite_index)
        else:
            actual_index = int(self.current_sprite_index)

        self.image = self.sprites[actual_index]

        self.current_position.x = pygame.math.lerp(self.current_position.x, self.x, 0.05)
        self.current_position.y = pygame.math.smoothstep(self.current_position.y, self.y+0.1, 0.15)

    def handle_input(self):
        pressed_keys = pygame.key.get_pressed()

        if pressed_keys[K_UP]:
            self.begin_animation()
            
        if pressed_keys[K_DOWN]:
            self.begin_animation(reverse=True)

    def begin_animation(self, reverse = False):
        if self.is_animating: 
            return

        self.is_animating = True
        self.reverse = reverse
        if reverse:
            self.move_coordinates(0, 1)
        else:
            self.move_coordinates(0, -1)

    def move_coordinates(self, x, y):
        self.x += x
        self.y += y

        if self.x >= constants.WORLD_SIZE:
            self.x = 0
            self.current_position.x = self.x + 0.5

        if self.x < 0:
            self.x = constants.WORLD_SIZE-1
            self.current_position.x = self.x - 0.5

        if self.y >= constants.WORLD_SIZE:
            self.y = 0
            self.current_position.y = self.y - 0.5

        if self.y < 0:
            self.y = constants.WORLD_SIZE-1
            self.current_position.y = self.y + 0.5

