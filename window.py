# -*- coding: utf-8 -*-

import pygame
from room_base import Room_Base


class Window(Room_Base):
    IMAGE_SIZE = (1014, 676)

    def __init__(self, screen, lock_flag):
        super().__init__(screen, lock_flag)

        # 画像の読み込み
        self.img_room = pygame.image.load(
            "res/window/window.png"
        )

        self.img_locker_zoom = pygame.image.load(
            "res/window/locker_zoom.png"
        )

        self.img_locker_open = pygame.image.load(
            "res/window/locker_open.png"
        )

        self.img_frame_zoom = pygame.image.load(
            "res/window/frame_zoom.png"
        )

        self.img_sheet_so = pygame.transform.smoothscale(
            pygame.image.load("res/window/cheat_sheet_so.png"),
            (120, 120)
        )

        self.img_sheet_u = pygame.transform.smoothscale(
            pygame.image.load("res/window/cheat_sheet_u.png"),
            (120, 120)
        )

        # 部屋全体でのクリック範囲
        self.locker_rect = pygame.Rect(806, 435, 166, 127)
        self.frame_rect = pygame.Rect(373, 452, 115, 77)

        # 拡大画面でのクリック範囲
        self.door_closed_rect = pygame.Rect(285, 308, 545, 308)
        self.door_open_rect = pygame.Rect(166, 288, 783, 348)
        self.frame_zoom_rect = pygame.Rect(207, 118, 600, 400)

        # 紙の表示位置
        self.sheet_u_pos = (498, 482)
        self.sheet_so_pos = (447, 535)

        # 状態管理
        self.view = "room"
        self.locker_open = False
        self.frame_moved = False

        # ヒントの発見状態
        self.locker_discovered = False
        self.frame_discovered = False

        self.canvas = pygame.Surface(self.IMAGE_SIZE)

    def click_event(self, x, y):

        # ウィンドウの座標を画像の座標に変換
        x = x * self.IMAGE_SIZE[0] / self.screen.get_width()
        y = y * self.IMAGE_SIZE[1] / self.screen.get_height()

        # 通常画面
        if self.view == "room":

            if self.locker_rect.collidepoint(x, y):
                self.view = "locker"

            elif self.frame_rect.collidepoint(x, y):
                self.view = "frame"

        # ロッカーの拡大画面
        elif self.view == "locker":

            if self.locker_open:
                door = self.door_open_rect
            else:
                door = self.door_closed_rect

            if door.collidepoint(x, y):
                self.locker_open = not self.locker_open

                # ヒント発見を記録
                if self.locker_open:
                    self.locker_discovered = True

            else:
                self.view = "room"

        # 額縁の拡大画面
        elif self.view == "frame":

            if self.frame_zoom_rect.collidepoint(x, y):
                self.frame_moved = True

                # ヒント発見を記録
                self.frame_discovered = True

            else:
                self.view = "room"

    # 画面サイズに合わせてハイライトの座標を変換
    def highlight_rect(self, rect):

        scale_x = self.screen.get_width() / self.IMAGE_SIZE[0]
        scale_y = self.screen.get_height() / self.IMAGE_SIZE[1]

        scaled_rect = pygame.Rect(
            round(rect.x * scale_x),
            round(rect.y * scale_y),
            round(rect.width * scale_x),
            round(rect.height * scale_y)
        )

        self.draw_highlight(scaled_rect)

    def draw(self):

        # 通常画面
        if self.view == "room":
            self.canvas.blit(self.img_room, (0, 0))

        # ロッカーの拡大画面
        elif self.view == "locker":

            if self.locker_open:

                self.canvas.blit(self.img_locker_open, (0, 0))
                self.canvas.blit(self.img_sheet_u, self.sheet_u_pos)

            else:

                self.canvas.blit(self.img_locker_zoom, (0, 0))

        # 額縁の拡大画面
        elif self.view == "frame":

            self.canvas.blit(self.img_frame_zoom, (0, 0))

            if self.frame_moved:
                self.canvas.blit(self.img_sheet_so, self.sheet_so_pos)

        # 画面に描画
        self.screen.blit(
            pygame.transform.smoothscale(
                self.canvas, self.screen.get_size()
            ), (0, 0)
        )

        # 黄色ハイライト
        if self.view == "room":

            # 未発見のロッカーのみ
            if not self.locker_discovered:
                self.highlight_rect(self.locker_rect)

            # 未発見の額縁のみ
            if not self.frame_discovered:
                self.highlight_rect(self.frame_rect)

        elif self.view == "locker":

            # ヒント発見前のみ黄色くする
            if not self.locker_discovered:
                self.highlight_rect(self.door_closed_rect)

        elif self.view == "frame":

            # ヒント発見前のみ黄色くする
            if not self.frame_discovered:
                self.highlight_rect(self.frame_zoom_rect)