import sys
import pygame
from sudoku_board import Board
WIDTH = 540
BOARD_HEIGHT = 540
HEIGHT = 600
BG = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (200, 200, 200)
DARK = (60, 60, 60)
LEVELS = [("EASY", "easy"), ("MEDIUM", "medium"), ("HARD", "hard")]
def draw_button(screen, font, text, rect):
    pygame.draw.rect(screen, GRAY, rect)
    pygame.draw.rect(screen, BLACK, rect, 3)
    label = font.render(text, True, BLACK)
    screen.blit(label, label.get_rect(center=rect.center))
def centered_text(screen, font, text, y, color=BLACK):
    label = font.render(text, True, color)
    screen.blit(label, label.get_rect(center=(WIDTH // 2, y)))
def start_buttons():
    return [(name, key, pygame.Rect(WIDTH // 2 - 100, 300 + i * 80, 200, 55)) for i, (name, key) in enumerate(LEVELS)]
def game_buttons():
    return {"RESET": pygame.Rect(40, 550, 130, 40), "RESTART": pygame.Rect(205, 550, 130, 40), "EXIT": pygame.Rect(370, 550, 130, 40)}
def draw_start(screen, title_font, text_font, button_font):
    screen.fill(BG)
    centered_text(screen, title_font, "Welcome to Sudoku", 150)
    centered_text(screen, text_font, "Select Game Mode:", 240)
    for name, key, rect in start_buttons():
        draw_button(screen, button_font, name, rect)
def draw_game(screen, board, button_font):
    screen.fill(BG)
    board.draw()
    for name, rect in game_buttons().items():
        draw_button(screen, button_font, name, rect)
def draw_end(screen, title_font, button_font, won):
    screen.fill(BG)
    if won:
        centered_text(screen, title_font, "Game Won!", 220)
        draw_button(screen, button_font, "EXIT", pygame.Rect(WIDTH // 2 - 80, 320, 160, 55))
    else:
        centered_text(screen, title_font, "Game Over :(", 220)
        draw_button(screen, button_font, "RESTART", pygame.Rect(WIDTH // 2 - 80, 320, 160, 55))
def end_button_rect():
    return pygame.Rect(WIDTH // 2 - 80, 320, 160, 55)
def finish_if_full(board):
    if board.is_full():
        board.update_board()
        return "won" if board.check_board() else "over"
    return "game"
def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Sudoku")
    title_font = pygame.font.Font(None, 64)
    text_font = pygame.font.Font(None, 44)
    button_font = pygame.font.Font(None, 32)
    state = "start"
    board = None
    selected = None
    sketches = {}
    clock = pygame.time.Clock()
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                pos = event.pos
                if state == "start":
                    for name, key, rect in start_buttons():
                        if rect.collidepoint(pos):
                            board = Board(WIDTH, BOARD_HEIGHT, screen, key)
                            selected = None
                            sketches = {}
                            state = "game"
                elif state == "game":
                    buttons = game_buttons()
                    if buttons["RESET"].collidepoint(pos):
                        board.reset_to_original()
                        sketches = {}
                    elif buttons["RESTART"].collidepoint(pos):
                        state = "start"
                        board = None
                        selected = None
                        sketches = {}
                    elif buttons["EXIT"].collidepoint(pos):
                        pygame.quit()
                        sys.exit()
                    else:
                        cell = board.click(pos[0], pos[1])
                        if cell is not None:
                            selected = cell
                            board.select(cell[0], cell[1])
                elif end_button_rect().collidepoint(pos):
                    if state == "won":
                        pygame.quit()
                        sys.exit()
                    state = "start"
                    board = None
                    selected = None
                    sketches = {}
            if event.type == pygame.KEYDOWN and state == "game":
                if event.key in (pygame.K_UP, pygame.K_DOWN, pygame.K_LEFT, pygame.K_RIGHT):
                    row, col = selected if selected is not None else (0, 0)
                    if selected is not None:
                        if event.key == pygame.K_UP:
                            row = max(0, row - 1)
                        elif event.key == pygame.K_DOWN:
                            row = min(8, row + 1)
                        elif event.key == pygame.K_LEFT:
                            col = max(0, col - 1)
                        else:
                            col = min(8, col + 1)
                    selected = (row, col)
                    board.select(row, col)
                elif selected is not None:
                    if event.key in (pygame.K_BACKSPACE, pygame.K_DELETE):
                        board.clear()
                        sketches.pop(selected, None)
                    elif event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                        if selected in sketches:
                            board.place_number(sketches.pop(selected))
                            board.update_board()
                            state = finish_if_full(board)
                    else:
                        digit = event.unicode
                        if digit in "123456789" and digit != "":
                            board.sketch(int(digit))
                            sketches[selected] = int(digit)
        if state == "start":
            draw_start(screen, title_font, text_font, button_font)
        elif state == "game":
            draw_game(screen, board, button_font)
        else:
            draw_end(screen, title_font, button_font, state == "won")
        pygame.display.flip()
        clock.tick(30)
if __name__ == "__main__":
    main()
