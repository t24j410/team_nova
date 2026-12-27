
# -*- coding: utf-8 -*-
"""
@author: Ozaki
"""

import pygame
import sys
from front import Front
from back import Back
from window import Window
from vent import Vent
from locker_control import LockerControl


def main():
    pygame.init()

    # BGMの初期化
    pygame.mixer.init()

    width = 1015
    height = 676
    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption("不思議な教室からの脱出")
    clock = pygame.time.Clock()

    # BGMファイル
    title_bgm = "res/BGM/title.mp3"
    game_bgm = "res/BGM/game.mp3"

    # BGMの音量
    title_volume = 0.2
    game_volume = 0.1

    # BGMを再生する関数
    def play_bgm(path, volume):
        pygame.mixer.music.stop()
        pygame.mixer.music.load(path)
        pygame.mixer.music.set_volume(volume)
        pygame.mixer.music.play(-1)

    # タイトルBGMを再生
    play_bgm(title_bgm, title_volume)

    # タイトル画面の背景画像
    title_bg = pygame.image.load(
        "res/window/window.png"
    ).convert()

    title_bg = pygame.transform.smoothscale(
        title_bg, (width, height)
    )

    # 背景を暗くするフィルター
    dark_filter = pygame.Surface((width, height))
    dark_filter.fill((0, 0, 0))
    dark_filter.set_alpha(170)

    # フォント設定
    title_font = pygame.font.SysFont(
        "meiryo", 48, bold=True
    )
    button_font = pygame.font.SysFont(
        "meiryo", 32, bold=True
    )
    text_font = pygame.font.SysFont("meiryo", 20)
    story_font = pygame.font.SysFont("meiryo", 25)
    hint_font = pygame.font.SysFont("meiryo", 22)
    small_font = pygame.font.SysFont("meiryo", 16)
    clear_font = pygame.font.SysFont(
        "meiryo", 72, bold=True
    )

    # 画面の状態
    scene = "title"

    # あらすじ
    story_lines = [
        "……ここはどこだ？",
        "",
        "目を覚ますと、そこは見覚えのない教室だった。",
        "周囲を見渡しても、誰もいない。",
        "",
        "教室の扉には鍵がかかっているようだ。",
        "どこかに脱出するための手がかりが",
        "隠されているかもしれない。",
        "",
        "どうにかして、ここから脱出しなければ……。"
    ]

    # エピローグ
    ending_lines = [
        "出口を抜けると、眩しい光が差し込んだ。",
        "",
        "振り返ると、そこにあったはずの教室は",
        "跡形もなく消えていた。",
        "",
        "あの教室は一体何だったのだろうか。",
        "それは、今となっては分からない。",
        "",
        "ただ一つ確かなことは、",
        "無事に帰ることができたということだ。"
    ]

    # あとがき
    afterword_lines = [
        "最後までプレイしていただき、",
        "ありがとうございました。",
        "",
        "教室に隠された謎や仕掛けを、",
        "楽しんでいただけたでしょうか。",
        "",
        "少しでも皆さんの記憶に残る作品に",
        "なっていれば幸いです。"
    ]

    # 文字送りの設定
    story_chars = 0
    story_speed = 45
    story_start_time = 0

    # 発見済みヒント
    found_hints = []
    hint_message = ""

    # クリア画面の表示開始時間
    clear_start_time = 0

    # スタートボタン
    start_button = pygame.Rect(0, 0, 320, 70)
    start_button.center = (width // 2, 390)

    # タイトルへ戻るボタン
    return_button = pygame.Rect(0, 0, 320, 65)
    return_button.center = (width // 2, 590)

    # ゲームの初期状態
    lock_flag = [False, False]
    locker = LockerControl()

    room_state = 0

    room_ctrl = [
        Front(screen, lock_flag, locker),
        Back(screen, lock_flag, locker),
        Window(screen, lock_flag),
        Vent(screen, lock_flag),
    ]

    back_room = room_ctrl[1]
    window_room = room_ctrl[2]
    vent_room = room_ctrl[3]

    # ゲームを初期化する関数
    def reset_game():

        nonlocal lock_flag
        nonlocal locker
        nonlocal room_state
        nonlocal room_ctrl
        nonlocal back_room
        nonlocal window_room
        nonlocal vent_room
        nonlocal hint_message
        nonlocal story_chars
        nonlocal story_start_time
        nonlocal clear_start_time

        lock_flag = [False, False]
        locker = LockerControl()
        room_state = 0

        room_ctrl = [
            Front(screen, lock_flag, locker),
            Back(screen, lock_flag, locker),
            Window(screen, lock_flag),
            Vent(screen, lock_flag),
        ]

        back_room = room_ctrl[1]
        window_room = room_ctrl[2]
        vent_room = room_ctrl[3]

        found_hints.clear()
        hint_message = ""

        story_chars = 0
        story_start_time = 0
        clear_start_time = 0

    # 文字を中央に表示する関数
    def draw_text(text, font, color, y):

        img = font.render(text, True, color)

        rect = img.get_rect(
            center=(width // 2, y)
        )

        screen.blit(img, rect)

    # ボタンを描画する関数
    def draw_button(rect, text):

        mouse_pos = pygame.mouse.get_pos()

        if rect.collidepoint(mouse_pos):
            button_color = (110, 110, 110)
        else:
            button_color = (35, 35, 35)

        pygame.draw.rect(
            screen,
            button_color,
            rect,
            border_radius=8
        )

        pygame.draw.rect(
            screen,
            (200, 200, 200),
            rect,
            width=2,
            border_radius=8
        )

        button_text = button_font.render(
            text,
            True,
            (255, 255, 255)
        )

        screen.blit(
            button_text,
            button_text.get_rect(center=rect.center)
        )

    # クリック案内を点滅表示
    def draw_continue(y=590):

        if pygame.time.get_ticks() % 1200 < 800:

            draw_text(
                "- Click to continue -",
                text_font,
                (170, 170, 170),
                y
            )

    # 文字送りを開始する関数
    def start_story():

        nonlocal story_chars
        nonlocal story_start_time

        story_chars = 0
        story_start_time = pygame.time.get_ticks()

    # 文字送りの描画
    def draw_story(lines, start_y=115):

        remaining = story_chars

        for i, line in enumerate(lines):

            visible_text = line[:remaining]

            draw_text(
                visible_text,
                story_font,
                (235, 235, 235),
                start_y + i * 40
            )

            remaining = max(
                0, remaining - len(line)
            )

    # 拡大表示を解除する関数
    def reset_view():

        pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)

        room_ctrl[0].clock_zoom = False
        room_ctrl[0].clock_flipped = False

        room_ctrl[0].book_zoom = False
        room_ctrl[0].book_open = False

        back_room.hint_zoom = False
        window_room.view = "room"
        vent_room.panel_visible = False
        vent_room.hint_hover = False

    # ヒントを登録する関数
    def discover_hint(hint):

        nonlocal hint_message

        if hint not in found_hints:

            found_hints.append(hint)
            hint_message = hint

    # 各部屋の状態からヒント発見を判定
    def check_hints():

        if room_state == 0:
            if room_ctrl[0].clock_zoom and room_ctrl[0].clock_flipped:
                discover_hint("ぎ 3")

            if room_ctrl[0].book_zoom and room_ctrl[0].book_open:
                discover_hint("ょ 4")

        elif room_state == 1:


            if back_room.cleaning_open:
                discover_hint("つ 2")

            if back_room.hint_zoom:
                discover_hint("き 7")

        elif room_state == 2:

            if window_room.frame_moved:
                discover_hint("そ 1")

            if window_room.locker_open:
                discover_hint("う 5")

        elif room_state == 3:

            if vent_room.hint_revealed:
                discover_hint("し 6")

    # 発見済みヒントの描画
    def draw_hints():

        bar = pygame.Surface(
            (width, 76), pygame.SRCALPHA
        )

        bar.fill((0, 0, 0, 190))
        screen.blit(bar, (0, 0))

        # ヒントの総数は表示しない
        label = small_font.render(
            "発見したヒント",
            True,
            (235, 235, 235)
        )

        screen.blit(label, (20, 5))

        if not found_hints:

            empty_text = small_font.render(
                "まだヒントを発見していない",
                True,
                (180, 180, 180)
            )

            screen.blit(empty_text, (20, 38))

        else:

            for i, hint in enumerate(found_hints):

                rect = pygame.Rect(
                    20 + i * 105,
                    29,
                    90,
                    38
                )

                pygame.draw.rect(
                    screen,
                    (245, 235, 210),
                    rect,
                    border_radius=4
                )

                pygame.draw.rect(
                    screen,
                    (180, 165, 140),
                    rect,
                    width=1,
                    border_radius=4
                )

                text = hint_font.render(
                    hint,
                    True,
                    (65, 50, 40)
                )

                screen.blit(
                    text,
                    text.get_rect(center=rect.center)
                )

    # ヒント発見時のセリフ描画
    def draw_hint_message():

        if not hint_message:
            return

        shade = pygame.Surface(
            (width, height), pygame.SRCALPHA
        )

        shade.fill((0, 0, 0, 65))
        screen.blit(shade, (0, 0))

        message_box = pygame.Surface(
            (width - 60, 145),
            pygame.SRCALPHA
        )

        message_box.fill((0, 0, 0, 230))

        screen.blit(
            message_box,
            (30, height - 175)
        )

        pygame.draw.rect(
            screen,
            (220, 220, 220),
            (30, height - 175, width - 60, 145),
            width=2,
            border_radius=5
        )

        # セリフの内容を切り替える
        if hint_message == "locker_open":
            message1 = "カチャッ……。"
            message2 = "どこかでロッカーの開く音が聞こえた。"
        else:
            message1 = "なんだこの紙は……。"
            message2 = f"「{hint_message}」……？"

        line1 = hint_font.render(
            message1,
            True,
            (255, 255, 255)
        )

        line2 = hint_font.render(
            message2,
            True,
            (255, 255, 255)
        )

        screen.blit(
            line1, (55, height - 150)
        )

        screen.blit(
            line2, (55, height - 110)
        )

        if pygame.time.get_ticks() % 1200 < 800:

            guide = small_font.render(
                "クリックで閉じる ▼",
                True,
                (200, 200, 200)
            )

            screen.blit(
                guide,
                (
                    width - guide.get_width() - 55,
                    height - 65
                )
            )

    # メインループ
    while True:

        x, y = pygame.mouse.get_pos()
        now = pygame.time.get_ticks()

        active_lines = []

        if scene == "story":
            active_lines = story_lines

        elif scene == "ending":
            active_lines = ending_lines

        elif scene == "afterword":
            active_lines = afterword_lines

        # 文字送り処理
        story_length = sum(
            len(line) for line in active_lines
        )

        if active_lines:

            story_chars = min(
                story_length,
                max(
                    story_chars,
                    (now - story_start_time) // story_speed
                )
            )

        # イベント処理
        for event in pygame.event.get():

            # ゲーム終了
            if event.type == pygame.QUIT:
                pygame.mixer.music.stop()
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.music.stop()
                    pygame.quit()
                    sys.exit()

            # タイトル画面
            if scene == "title":

                if event.type == pygame.MOUSEBUTTONDOWN:

                    if event.button == 1:

                        if start_button.collidepoint(event.pos):

                            # タイトルBGMを停止
                            pygame.mixer.music.stop()

                            scene = "story"
                            start_story()

                            story_length = sum(
                                len(line) for line in story_lines
                            )

                continue

            # あらすじ画面
            if scene == "story":

                if event.type == pygame.MOUSEBUTTONDOWN:

                    if event.button == 1:

                        if story_chars < story_length:
                            story_chars = story_length

                        else:

                            scene = "game"

                            # ゲームBGMを無限ループ再生
                            play_bgm(
                                game_bgm,
                                game_volume
                            )

                continue

            # クリア画面
            if scene == "clear":

                if event.type == pygame.MOUSEBUTTONDOWN:

                    if event.button == 1:

                        if now - clear_start_time >= 1000:

                            scene = "ending"
                            start_story()

                            story_length = sum(
                                len(line) for line in ending_lines
                            )

                continue

            # エピローグ画面
            if scene == "ending":

                if event.type == pygame.MOUSEBUTTONDOWN:

                    if event.button == 1:

                        if story_chars < story_length:
                            story_chars = story_length

                        else:

                            scene = "afterword"
                            start_story()

                            story_length = sum(
                                len(line) for line in afterword_lines
                            )

                continue

            # あとがき画面
            if scene == "afterword":

                if event.type == pygame.MOUSEBUTTONDOWN:

                    if event.button == 1:

                        if story_chars < story_length:

                            story_chars = story_length

                        elif return_button.collidepoint(event.pos):

                            reset_game()
                            scene = "title"

                            # タイトルBGMを再生
                            play_bgm(
                                title_bgm,
                                title_volume
                            )

                continue

            # セリフ表示中の操作
            if hint_message:

                if event.type == pygame.MOUSEBUTTONDOWN:

                    if event.button == 1:
                        hint_message = ""

                continue

            # ゲーム中のクリック処理
            if event.type == pygame.MOUSEBUTTONDOWN:

                if event.button == 1:

                    click_x, click_y = event.pos

                    if click_y < 76:
                        continue

                    if click_x < width:

                        was_open = locker.is_open

                        room_ctrl[room_state].click_event(
                            click_x, click_y
                        )

                        if not was_open and locker.is_open:
                            hint_message = "locker_open"

                        check_hints()

                        # 脱出成功の判定
                        if vent_room.escaped:

                            # ゲームBGMをフェードアウト
                            pygame.mixer.music.fadeout(1500)

                            scene = "clear"

                            clear_start_time = (
                                pygame.time.get_ticks()
                            )

                            hint_message = ""
                            continue

            # ゲーム中のキー操作
            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_LEFT:

                    if room_state > 0:

                        reset_view()
                        room_state -= 1

                elif event.key == pygame.K_RIGHT:

                    if room_state < len(room_ctrl) - 1:

                        reset_view()
                        room_state += 1

                elif event.key == pygame.K_a:

                    lock_flag[0] = not lock_flag[0]

                elif event.key == pygame.K_b:

                    lock_flag[1] = not lock_flag[1]

        # ==================================
        # タイトル画面の描画
        # ==================================
        if scene == "title":

            screen.blit(title_bg, (0, 0))
            screen.blit(dark_filter, (0, 0))

            draw_text(
                "E S C A P E   G A M E",
                text_font,
                (200, 200, 200),
                130
            )

            draw_text(
                "不思議な教室からの脱出",
                title_font,
                (255, 250, 235),
                200
            )

            draw_text(
                "目を覚ますと、そこは見知らぬ教室だった。",
                text_font,
                (220, 220, 220),
                280
            )

            draw_text(
                "隠された謎を解き、この教室から脱出せよ。",
                text_font,
                (220, 220, 220),
                315
            )

            draw_button(
                start_button,
                "GAME START"
            )

            pygame.draw.line(
                screen,
                (150, 150, 150),
                (200, 475),
                (815, 475),
                1
            )

            draw_text(
                "操作説明",
                button_font,
                (240, 240, 240),
                515
            )

            draw_text(
                "← → キー：視点移動",
                text_font,
                (220, 220, 220),
                560
            )

            draw_text(
                "マウス左クリック：調べる",
                text_font,
                (220, 220, 220),
                590
            )

            draw_text(
                "ESCキー：ゲーム終了",
                text_font,
                (220, 220, 220),
                620
            )

        # ==================================
        # あらすじ画面の描画
        # ==================================
        elif scene == "story":

            screen.fill((0, 0, 0))

            draw_story(story_lines)

            if story_chars >= story_length:
                draw_continue()

        # ==================================
        # ゲーム画面の描画
        # ==================================
        elif scene == "game":

            if hint_message:

                room_ctrl[room_state].pos_event(-1, -1)

            elif x < width:

                room_ctrl[room_state].pos_event(x, y)

            else:

                room_ctrl[room_state].pos_event(-1, -1)

            room_ctrl[room_state].do()

            screen.fill((0, 0, 0))
            room_ctrl[room_state].draw()

            draw_hints()
            draw_hint_message()

        # ==================================
        # クリア画面の描画
        # ==================================
        elif scene == "clear":

            screen.fill((8, 12, 10))

            draw_text(
                "C O N G R A T U L A T I O N S",
                text_font,
                (210, 185, 120),
                125
            )

            draw_text(
                "GAME CLEAR",
                clear_font,
                (255, 230, 160),
                235
            )

            pygame.draw.line(
                screen,
                (190, 160, 95),
                (200, 310),
                (815, 310),
                2
            )

            draw_text(
                "脱出おめでとう！",
                title_font,
                (255, 250, 235),
                380
            )

            draw_text(
                "あなたは無事に教室から脱出しました。",
                story_font,
                (220, 220, 220),
                445
            )

            draw_text(
                f"発見したヒント：{len(found_hints)} 個",
                text_font,
                (180, 180, 180),
                500
            )

            if now - clear_start_time >= 1000:
                draw_continue(600)

        # ==================================
        # エピローグ画面の描画
        # ==================================
        elif scene == "ending":

            screen.fill((0, 0, 0))

            draw_text(
                "E P I L O G U E",
                text_font,
                (150, 150, 150),
                55
            )

            draw_story(
                ending_lines,
                start_y=115
            )

            if story_chars >= story_length:

                draw_text(
                    "― END ―",
                    button_font,
                    (255, 245, 220),
                    535
                )

                draw_continue(610)

        # ==================================
        # あとがき画面の描画
        # ==================================
        elif scene == "afterword":

            screen.fill((0, 0, 0))

            draw_text(
                "あとがき",
                title_font,
                (255, 245, 220),
                80
            )

            draw_story(
                afterword_lines,
                start_y=165
            )

            if story_chars >= story_length:

                draw_text(
                    "Thank you for playing!",
                    story_font,
                    (210, 190, 140),
                    510
                )

                draw_button(
                    return_button,
                    "タイトルへ戻る"
                )

        pygame.display.update()
        clock.tick(30)


if __name__ == "__main__":
    main()
