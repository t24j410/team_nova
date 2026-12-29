import os
import pygame
from room_base import Room_Base


class PasslockControl:
    ANSWER = "そつぎょうしき"

    def __init__(self, font):
        self.font = font
        self.passcode = ""
        self.unlocked = False
        self.message = ""

        # ボタンの位置
        self.clear_rect = pygame.Rect(400, 561, 145, 43)
        self.delete_rect = pygame.Rect(560, 561, 158, 43)
        self.confirm_rect = pygame.Rect(733, 561, 159, 43)
        self.keys = []

        normal_rows = [
            "わらやまはなたさかあ",
            " り みひにちしきい",
            "をるゆむふぬつすくう",
            " れ めへねてせけえ",
            "んろよもほのとそこお",
        ]

        for row_index, row in enumerate(normal_rows):
            for column_index, character in enumerate(row):
                if character == " ":
                    continue

                rect = pygame.Rect(
                    123 + column_index * 78,
                    round(211.53 + row_index * 36.48),
                    67,
                    30,
                )
                self.keys.append((rect, character))

        extra_rows = [
            "がぎぐげござじずぜぞだぢ",
            "づでどばびぶべぼぱぴぷぺ",
            "ぽゔぁぃぅぇぉゃゅょっゎ",
        ]

        for row_index, row in enumerate(extra_rows):
            for column_index, character in enumerate(row):
                rect = pygame.Rect(
                    123 + column_index * 65,
                    426 + row_index * 41,
                    54,
                    34,
                )
                self.keys.append((rect, character))

    def onclick(self, x, y):

        # 全消去
        if self.clear_rect.collidepoint(x, y):
            self.passcode = ""
            self.message = ""
            return

        # 一文字消去
        if self.delete_rect.collidepoint(x, y):
            self.passcode = self.passcode[:-1]
            self.message = ""
            return

        # 決定
        if self.confirm_rect.collidepoint(x, y):
            self.unlock()
            return

        # 文字入力
        for rect, character in self.keys:
            if rect.collidepoint(x, y):
                candidate = self.passcode + character

                if self.font.size(candidate)[0] <= 720:
                    self.passcode = candidate
                    self.message = ""
                return

    def unlock(self):
        if self.passcode == self.ANSWER:
            self.unlocked = True
            self.message = ""
        else:
            self.message = "ちがうようだ。もう一度入力しよう"

    def disp_passcode(self, canvas):
        text = self.font.render(
            self.passcode, True, (73, 61, 51)
        )
        canvas.blit(text, (145, 145))


class Vent(Room_Base):
    IMAGE_SIZE = (1015, 676)

    def __init__(self, screen, lock_flag):
        super().__init__(screen, lock_flag)

        self.panel_visible = False
        self.hint_revealed = False
        self.hint_hover = False
        self.escaped = False

        image_dir = os.path.join(
            os.path.dirname(__file__), "res", "vent", "vent"
        )

        self.img_room = self.load_image(
            image_dir, "vent_lock.png"
        )

        self.img_hint = self.load_image(
            image_dir, "vent_hinnto_matched.png"
        )

        self.img_panel = self.load_image(
            image_dir, "panel.png"
        )

        self.img_open = self.load_image(
            image_dir, "vent_open.png"
        )

        self.hint_rect = pygame.Rect(128, 499, 85, 85)
        self.panel_rect = pygame.Rect(430, 453, 145, 112)
        self.exit_rect = pygame.Rect(323, 297, 177, 324)
        self.back_rect = pygame.Rect(123, 561, 135, 43)

        font_path = pygame.font.match_font(
            "meiryo,yugothic,msgothic,hiraginosans,"
            "notosanscjkjp,notosanscjk"
        )

        self.font = pygame.font.Font(font_path, 30)
        self.small_font = pygame.font.Font(font_path, 20)
        self.large_font = pygame.font.Font(font_path, 52)

        self.passlock = PasslockControl(self.font)
        self.canvas = pygame.Surface(self.IMAGE_SIZE)

    def load_image(self, directory, filename):
        image = pygame.image.load(
            os.path.join(directory, filename)
        ).convert_alpha()

        return pygame.transform.smoothscale(
            image, self.IMAGE_SIZE
        )

    def image_position(self, x, y):
        return (x, y)

    def pos_event(self, x, y):
        position = self.image_position(x, y)

        self.hint_hover = (
            not self.panel_visible
            and not self.passlock.unlocked
            and not self.hint_revealed
            and not self.escaped
            and self.hint_rect.collidepoint(position)
        )

    def click_event(self, x, y):
        position = self.image_position(x, y)

        if self.escaped:
            return

        if self.panel_visible:
            if self.back_rect.collidepoint(position):
                self.panel_visible = False
                return

            self.passlock.onclick(*position)

            if self.passlock.unlocked:
                self.panel_visible = False
            return

        if self.passlock.unlocked:
            if self.exit_rect.collidepoint(position):
                self.escaped = True
            return

        if self.hint_rect.collidepoint(position):
            self.hint_revealed = True
            self.hint_hover = False

        elif self.panel_rect.collidepoint(position):
            self.panel_visible = True
            self.hint_hover = False
            self.passlock.message = ""

    def do(self):
        pass

    # ボタンを描画する共通処理
    def draw_button(
        self, canvas, rect, label,
        bg_color, text_color
    ):
        pygame.draw.rect(
            canvas,
            bg_color,
            rect,
            border_radius=6,
        )

        pygame.draw.rect(
            canvas,
            (153, 133, 117),
            rect,
            width=1,
            border_radius=6,
        )

        text = self.small_font.render(
            label, True, text_color
        )

        canvas.blit(
            text,
            text.get_rect(center=rect.center),
        )

    def draw(self):
        canvas = self.canvas
        canvas.fill((0, 0, 0))

        # 背景の描画
        if self.passlock.unlocked:
            canvas.blit(self.img_open, (0, 0))

        elif self.hint_revealed:
            canvas.blit(self.img_hint, (0, 0))

        else:
            canvas.blit(self.img_room, (0, 0))

        # パスロック画面
        if self.panel_visible:
            canvas.blit(self.img_panel, (0, 0))
            self.passlock.disp_passcode(canvas)

            # 元の消去・決定ボタンを背景色で隠す
            panel_color = canvas.get_at((350, 580))

            pygame.draw.rect(
                canvas,
                panel_color,
                pygame.Rect(395, 555, 505, 55),
            )

            # 戻るボタン
            self.draw_button(
                canvas,
                self.back_rect,
                "戻る",
                (230, 215, 200),
                (73, 61, 51),
            )

            # 全消去ボタン
            self.draw_button(
                canvas,
                self.passlock.clear_rect,
                "全消去",
                (230, 215, 200),
                (73, 61, 51),
            )

            # 一文字消去ボタン
            self.draw_button(
                canvas,
                self.passlock.delete_rect,
                "一文字消去",
                (189, 173, 155),
                (73, 61, 51),
            )

            # 決定ボタン
            self.draw_button(
                canvas,
                self.passlock.confirm_rect,
                "決定",
                (116, 102, 89),
                (255, 245, 230),
            )

            message = self.small_font.render(
                self.passlock.message,
                True,
                (160, 65, 55),
            )

            canvas.blit(message, (123, 615))

        # 黄色ハイライト
        if not self.escaped:

            # パスロック操作中
            if self.panel_visible:

                self.draw_highlight(
                    self.back_rect, canvas
                )

                self.draw_highlight(
                    self.passlock.clear_rect, canvas
                )

                self.draw_highlight(
                    self.passlock.delete_rect, canvas
                )

                self.draw_highlight(
                    self.passlock.confirm_rect, canvas
                )

                # ひらがなの入力キー
                for rect, character in self.passlock.keys:
                    self.draw_highlight(rect, canvas)

            # 開錠後の出口
            elif self.passlock.unlocked:

                self.draw_highlight(
                    self.exit_rect, canvas
                )

            # 通常画面
            else:

                # 未発見のヒント
                if not self.hint_revealed:
                    self.draw_highlight(
                        self.hint_rect, canvas
                    )

                # パスロックの操作盤
                self.draw_highlight(
                    self.panel_rect, canvas
                )

        # 脱出成功画面
        if self.escaped:
            shade = pygame.Surface(
                self.IMAGE_SIZE, pygame.SRCALPHA
            )

            shade.fill((0, 0, 0, 165))
            canvas.blit(shade, (0, 0))

            text = self.large_font.render(
                "脱出成功！", True, (255, 245, 220)
            )

            canvas.blit(
                text,
                text.get_rect(center=(507, 338)),
            )

        self.screen.blit(canvas, (0, 0))