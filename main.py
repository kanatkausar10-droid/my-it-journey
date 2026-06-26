import pygame
from button import Button
from data import portfolio

pygame.init()

WIDTH = 1000
HEIGHT = 700

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("My IT Journey")

title_font = pygame.font.SysFont("Arial", 40)
text_font = pygame.font.SysFont("Arial", 28)

clock = pygame.time.Clock()

back_rect = pygame.Rect(20, 20, 120, 40)

buttons = []

y = 120

for section in portfolio.keys():
    buttons.append(
        Button(section, 50, y, 250, 50)
    )
    y += 70

current_section = None

running = True

while running:

    screen.fill((20, 25, 40))

    title = title_font.render(
        "MY IT JOURNEY",
        True,
        (255, 255, 255)
    )

    screen.blit(title, (350, 30))

    for button in buttons:
        button.draw(screen, text_font)

    if current_section:

        pygame.draw.rect(screen, (200, 80, 80), back_rect, border_radius=8)

        back_text = text_font.render("Назад", True, (255, 255, 255))
        screen.blit(back_text, (45, 30))

        title_text = title_font.render(
            current_section,
            True,
            (255, 255, 255)
        )

        screen.blit(title_text, (380, 120))

        lines = portfolio[current_section].split("\n")

        y_text = 200

        for line in lines:
            text = text_font.render(
                line,
                True,
                (220, 220, 220)
            )

            screen.blit(text, (350, y_text))

            y_text += 35

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if current_section and back_rect.collidepoint(event.pos):
            current_section = None

        if event.type == pygame.MOUSEBUTTONDOWN:

            for button in buttons:

                if button.rect.collidepoint(event.pos):
                    current_section = button.text

    pygame.display.flip()
    clock.tick(60)

pygame.quit()