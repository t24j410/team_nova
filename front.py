import pygame
from room_base import Room_Base


class Front(Room_Base):
    def __init__(self, screen, lock_flag, locker):
        super().__init__(screen, lock_flag)

        self.img_room = pygame.image.load("res/front/front.png")

        # ロッカー開錠ボタン
        self.locker = locker
        self.button_rect = pygame.Rect(930, 466, 27, 28)

        # 時計の状態
        self.clock_rect = pygame.Rect(403, 150, 62, 62)
        self.clock_zoom = False
        self.clock_flipped = False
        self.clock_discovered = False

        # 時計の表面
        self.img_clock = pygame.image.load(
            "res/front/clock_front.png"
        ).convert_alpha()

        # 時計の裏面
        self.img_clock_back = pygame.image.load(
            "res/front/clock_back.png"
        ).convert_alpha()

        # 時計の拡大サイズ
        self.img_clock = pygame.transform.smoothscale(
            self.img_clock, (400, 400)
        )

        self.img_clock_back = pygame.transform.smoothscale(
            self.img_clock_back, (400, 400)
        )

        self.clock_zoom_rect = self.img_clock.get_rect(
            center=self.screen.get_rect().center
        )

        # 時計裏のヒント
        self.img_clock_hint = pygame.image.load(
            "res/front/cheat_sheet_gi.png"
        ).convert_alpha()

        self.img_clock_hint = pygame.transform.smoothscale(
            self.img_clock_hint, (90, 90)
        )

        self.clock_hint_rect = self.img_clock_hint.get_rect(
            center=(
                self.clock_zoom_rect.centerx,
                self.clock_zoom_rect.top + 285
            )
        )

        # 本棚のクリック範囲
        self.shelf_rect = pygame.Rect(5, 380, 145, 100)

        # 本の状態
        self.book_zoom = False
        self.book_open = False
        self.book_discovered = False

        # 閉じた本
        self.img_book_closed = pygame.image.load(
            "res/front/book_closed.png"
        ).convert_alpha()

        # 開いた本
        self.img_book_open = pygame.image.load(
            "res/front/book_open.png"
        ).convert_alpha()

        # 本の表示サイズ
        self.img_book_closed = pygame.transform.smoothscale(
            self.img_book_closed, (500, 500)
        )

        self.img_book_open = pygame.transform.smoothscale(
            self.img_book_open, (500, 500)
        )

        self.book_zoom_rect = self.img_book_closed.get_rect(
            center=self.screen.get_rect().center
        )

        # 本に挟まっているヒント
        self.img_book_hint = pygame.image.load(
            "res/front/cheat_sheet_yo.png"
        ).convert_alpha()

        self.img_book_hint = pygame.transform.smoothscale(
            self.img_book_hint, (120, 120)
        )

        self.book_hint_rect = self.img_book_hint.get_rect(
            center=(
                self.book_zoom_rect.centerx + 110,
                self.book_zoom_rect.centery
            )
        )

    def click_event(self, x, y):

        # 時計の拡大中
        if self.clock_zoom:

            if self.clock_zoom_rect.collidepoint(x, y):
                self.clock_flipped = not self.clock_flipped

                # ヒント発見を記録
                if self.clock_flipped:
                    self.clock_discovered = True

            else:
                self.clock_zoom = False
                self.clock_flipped = False

            return

        # 本の拡大中
        if self.book_zoom:

            if self.book_zoom_rect.collidepoint(x, y):
                self.book_open = not self.book_open

                # ヒント発見を記録
                if self.book_open:
                    self.book_discovered = True

            else:
                self.book_zoom = False
                self.book_open = False

            return

        # 時計を拡大
        if self.clock_rect.collidepoint(x, y):
            self.clock_zoom = True
            self.clock_flipped = False

        # 本棚をクリック
        elif self.shelf_rect.collidepoint(x, y):
            self.book_zoom = True
            self.book_open = False

        # ロッカーを開錠
        elif self.button_rect.collidepoint(x, y):
            self.locker.push_button()

    def draw(self):

        self.screen.blit(self.img_room, (0, 0))

        mouse_pos = pygame.mouse.get_pos()

        # 拡大表示中は背景を暗くする
        if self.clock_zoom or self.book_zoom:

            shade = pygame.Surface(
                self.screen.get_size(), pygame.SRCALPHA
            )

            shade.fill((0, 0, 0, 150))
            self.screen.blit(shade, (0, 0))

        # 時計の拡大表示
        if self.clock_zoom:

            if self.clock_flipped:

                self.screen.blit(
                    self.img_clock_back, self.clock_zoom_rect
                )

                self.screen.blit(
                    self.img_clock_hint, self.clock_hint_rect
                )

            else:

                self.screen.blit(
                    self.img_clock, self.clock_zoom_rect
                )

            # 未発見の場合のみ黄色くする
            if not self.clock_discovered:
                self.draw_highlight(self.clock_zoom_rect)

            if self.clock_zoom_rect.collidepoint(mouse_pos):
                pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_HAND)
            else:
                pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)

        # 本の拡大表示
        elif self.book_zoom:

            if self.book_open:

                self.screen.blit(
                    self.img_book_open, self.book_zoom_rect
                )

                self.screen.blit(
                    self.img_book_hint, self.book_hint_rect
                )

            else:

                self.screen.blit(
                    self.img_book_closed, self.book_zoom_rect
                )

            # 未発見の場合のみ黄色くする
            if not self.book_discovered:
                self.draw_highlight(self.book_zoom_rect)

            if self.book_zoom_rect.collidepoint(mouse_pos):
                pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_HAND)
            else:
                pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)

        # 通常画面
        else:

            # 未開錠の場合のみ黄色くする
            if not self.locker.is_open:
                self.draw_highlight(self.button_rect)

            # 時計のヒントが未発見の場合
            if not self.clock_discovered:
                self.draw_highlight(self.clock_rect)

            # 本のヒントが未発見の場合
            if not self.book_discovered:
                self.draw_highlight(self.shelf_rect)

            # 発見済みでもカーソル変更は維持
            if (self.button_rect.collidepoint(mouse_pos)
                or self.clock_rect.collidepoint(mouse_pos)
                or self.shelf_rect.collidepoint(mouse_pos)):

                pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_HAND)

            else:
                pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)