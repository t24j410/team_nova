# -*- coding: utf-8 -*-
"""
Created on Thu Dec 10 16:05:46 2020

@author: rufiy
"""

import pygame
from room_base import Room_Base

class Front(Room_Base):
    def __init__(self, screen, lock_flag, locker):
        super().__init__(screen, lock_flag)
        self.img_room = pygame.image.load("res/front/front.png")

        self.locker = locker
        self.button_rect = pygame.Rect(930, 466, 27, 28)
        
    def click_event(self, x, y):
        if self.button_rect.collidepoint(x, y):
            self.locker.push_button()

            
    def draw(self):
        self.screen.blit(self.img_room, (0, 0))

        #マウスの現在地取得
        mouse_pos = pygame.mouse.get_pos()

        #ボタン上でカーソルを変更    
        if self.button_rect.collidepoint(mouse_pos):
                pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_HAND)
        else:
                pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)