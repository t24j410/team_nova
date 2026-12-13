# -*- coding: utf-8 -*-
"""
Created on Thu Dec 10 16:05:46 2020

@author: rufiy
"""

import pygame
from room_base import Room_Base

class Back(Room_Base):
    def __init__(self, screen, lock_flag):
        super().__init__(screen, lock_flag)
        self.img_room = pygame.image.load("res/back/classroom_back.png")
        self.img_room = pygame.transform.smoothscale(
            self.img_room, (1015, 676)
        )
        
        self.img_cleaning = pygame.image.load(
            "res/back/cleaning_locker_closed.png"
        ).convert_alpha()

        self.cleaning_rect = pygame.Rect(3, 286, 165, 339)

        self.cleaning_open = False


    def click_event(self, x, y):
        if self.cleaning_rect.collidepoint(x, y):
            self.cleaning_open = not self.cleaning_open

            
    def draw(self):
        room = self.img_room.copy()

        if not self.cleaning_open:
            room.blit(self.img_cleaning, self.cleaning_rect)

        self.screen.blit(
            pygame.transform.smoothscale(
                room, self.screen.get_size()
            ), (0, 0)
        )