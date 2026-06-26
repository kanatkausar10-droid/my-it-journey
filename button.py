import pygame

class Button:
    def __init__(self, text, x, y, width, height):
        self.text = text
        self.rect = pygame.Rect(x, y, width, height)

    def draw(self, screen, font):
        mouse = pygame.mouse.get_pos()

        color = (70, 130, 180)

        if self.rect.collidepoint(mouse):
            color = (100, 170, 220)

        pygame.draw.rect(screen, color, self.rect, border_radius=10)

        text_surface = font.render(self.text, True, (255, 255, 255))
        screen.blit(
            text_surface,
            (
                self.rect.centerx - text_surface.get_width() // 2,
                self.rect.centery - text_surface.get_height() // 2
            )
        )