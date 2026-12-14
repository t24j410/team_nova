# -*- coding: utf-8 -*-

import pygame
from room_base import Room_Base
from locker_control import LockerControl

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

        self.img_student = pygame.image.load(
            "res/back/student_locker_closed.png"
        ).convert_alpha()

        self.student_rect = pygame.Rect(402, 452, 96, 93)
        self.locker = LockerControl()
        self.img_hint = pygame.image.load(
            "res/back/cheat_sheet_ki.png"
        ).convert_alpha()

        self.img_hint = pygame.transform.smoothscale(
            self.img_hint, (35, 25)
        )

        self.hint_rect = pygame.Rect(430, 493, 35, 25)
        self.hint_zoom = False

        self.img_hint_large = pygame.image.load(
            "res/back/cheat_sheet_ki.png"
        ).convert_alpha()

        self.img_hint_large = pygame.transform.smoothscale(
            self.img_hint_large, (350, 250)
        )


    def click_event(self, x, y):
        x = x * 1015 / self.screen.get_width()
        y = y * 676 / self.screen.get_height()

        if self.hint_zoom:
            self.hint_zoom = False
            return

        if self.locker.is_open:
            if self.hint_rect.collidepoint(x, y):
                self.hint_zoom = True
                return

        if self.cleaning_rect.collidepoint(x, y):
            self.cleaning_open = not self.cleaning_open

        if self.student_rect.collidepoint(x, y):
            self.locker.push_button()
            
    def draw(self):
        room = self.img_room.copy()

        if not self.cleaning_open:
            room.blit(self.img_cleaning, self.cleaning_rect)

        self.locker.draw_locker(
            room, self.img_student, self.student_rect
        )

        if self.locker.is_open:
            room.blit(self.img_hint, self.hint_rect)
        
        self.screen.blit(
            pygame.transform.smoothscale(
                room, self.screen.get_size()
            ), (0, 0)
        )

        if self.hint_zoom:
            rect = self.img_hint_large.get_rect(
                center=self.screen.get_rect().center
            )
            self.screen.blit(self.img_hint_large, rect)