class LockerControl:
    def __init__(self):
        self.is_open = False

    def push_button(self):
        self.is_open = True

    def draw_locker(self, screen, image, rect):
        if not self.is_open:
            screen.blit(image, rect)