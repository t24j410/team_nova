# -*- coding: utf-8 -*-
"""
Created on Wed Dec  9 10:23:51 2020

@author: Ozaki
"""

import pygame


class Room_Base:
    def __init__(self, screen, lock_flag):
        self.screen = screen
        self.lock_flag = lock_flag

    def pos_event(self, x, y):
        pass

    def click_event(self, x, y):
        pass

    def next_state(self):
        return 0

    def do(self):
        pass

    def draw(self):
        pass

    # クリック可能な場所を黄色く表示する共通処理
    def draw_highlight(self, rect, canvas=None):
        if canvas is None:
            canvas = self.screen

        mouse_pos = pygame.mouse.get_pos()

        if rect.collidepoint(mouse_pos):
            highlight = pygame.Surface(
                rect.size, pygame.SRCALPHA
            )

            highlight.fill((255, 255, 0, 50))

            canvas.blit(highlight, rect.topleft)