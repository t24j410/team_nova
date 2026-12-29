# -*- coding: utf-8 -*-

import pygame
from room_base import Room_Base
from locker_control import LockerControl


class Back(Room_Base):
    def __init__(self, screen, lock_flag, locker):
        super().__init__(screen, lock_flag)

        self.img_room = pygame.image.load(
            "res/back/classroom_back.png"
        )

        self.img_room = pygame.transform.smoothscale(
            self.img_room, (1015, 676)
        )

        # 掃除用ロッカー
        self.img_cleaning = pygame.image.load(
            "res/back/cleaning_locker_closed.png"
        ).convert_alpha()

        self.cleaning_rect = pygame.Rect(3, 286, 165, 339)
        self.cleaning_open = False
        self.cleaning_discovered = False

        # 生徒用ロッカー
        self.img_student = pygame.image.load(
            "res/back/student_locker_closed.png"
        ).convert_alpha()

        self.student_rect = pygame.Rect(402, 452, 96, 93)
        self.locker = locker

        # ヒントの画像
        self.img_hint = pygame.image.load(
            "res/back/cheat_sheet_ki.png"
        ).convert_alpha()

        self.img_hint = pygame.transform.smoothscale(
            self.img_hint, (35, 25)
        )

        self.hint_rect = pygame.Rect(430, 493, 35, 25)
        self.hint_zoom = False
        self.hint_discovered = False

        # ヒントの拡大画像
        self.img_hint_large = pygame.image.load(
            "res/back/cheat_sheet_ki.png"
        ).convert_alpha()

        self.img_hint_large = pygame.transform.smoothscale(
            self.img_hint_large, (350, 250)
        )

    def click_event(self, x, y):

        x = x * 1015 / self.screen.get_width()
        y = y * 676 / self.screen.get_height()

        # ヒントの拡大表示を閉じる
        if self.hint_zoom:
            self.hint_zoom = False
            return

        # 生徒用ロッカー内のヒント
        if self.locker.is_open:
            if self.hint_rect.collidepoint(x, y):
                self.hint_zoom = True

                # ヒント発見を記録
                self.hint_discovered = True
                return

        # 掃除用ロッカーの開閉
        if self.cleaning_rect.collidepoint(x, y):
            self.cleaning_open = not self.cleaning_open

            # 探索済みとして記録
            if self.cleaning_open:
                self.cleaning_discovered = True

    # ハイライトの座標変換
    def highlight_rect(self, rect):

        scale_x = self.screen.get_width() / 1015
        scale_y = self.screen.get_height() / 676

        scaled_rect = pygame.Rect(
            round(rect.x * scale_x),
            round(rect.y * scale_y),
            round(rect.width * scale_x),
            round(rect.height * scale_y)
        )

        self.draw_highlight(scaled_rect)

    def draw(self):

        room = self.img_room.copy()

        # 掃除用ロッカー
        if not self.cleaning_open:
            room.blit(self.img_cleaning, self.cleaning_rect)

        # 生徒用ロッカー
        self.locker.draw_locker(
            room, self.img_student, self.student_rect
        )

        # 開錠後のヒント
        if self.locker.is_open:
            room.blit(self.img_hint, self.hint_rect)

        # 画面の描画
        self.screen.blit(
            pygame.transform.smoothscale(
                room, self.screen.get_size()
            ), (0, 0)
        )

        # 黄色ハイライト
        if not self.hint_zoom:

            # 未探索の掃除用ロッカー
            if not self.cleaning_discovered:
                self.highlight_rect(self.cleaning_rect)

            # 未発見のヒント
            if self.locker.is_open and not self.hint_discovered:
                self.highlight_rect(self.hint_rect)

        # ヒントの拡大表示
        if self.hint_zoom:

            rect = self.img_hint_large.get_rect(
                center=self.screen.get_rect().center
            )

            self.screen.blit(self.img_hint_large, rect)