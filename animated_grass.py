import pygame
from pygame.locals import *

class AnimatedGrass(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.sprites = [
            pygame.image.load("assets/images/grass1.png").convert_alpha(),
            pygame.image.load("assets/images/grass2.png").convert_alpha(),
            pygame.image.load("assets/images/grass3.png").convert_alpha(),
            pygame.image.load("assets/images/grass4.png").convert_alpha()
        ]
        
        self.current_sprite = 0
        self.image = self.sprites[self.current_sprite]
        self.rect = self.image.get_rect()
        self.is_animating = False
        self.loop_count = 2
        self.current_loop = 0
        
        self.animation_speed = 0.15
        
    def update(self):
        self.handle_input()

        if self.is_animating == True:
            self.current_sprite += self.animation_speed
        
        if self.current_sprite >= len(self.sprites):
            self.current_sprite = 0
            self.current_loop+=1
            
            if self.current_loop >= self.loop_count: 
                self.is_animating = False
                self.current_loop = 0
            
        self.image = self.sprites[int(self.current_sprite)]

    def handle_input(self):
        pressed_keys = pygame.key.get_pressed()

        if pressed_keys[K_UP]:
            self.play_animation()
        if pressed_keys[K_DOWN]:
            self.play_animation()

    def play_animation(self):
        self.is_animating = True