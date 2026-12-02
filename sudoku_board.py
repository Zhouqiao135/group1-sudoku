import pygame
from sudoku_generator import generate_sudoku

class Cell:
    def __init__(self, value, row, col, screen):
        self.value = value
        self.original_value = value
        self.row = row
        self.col = col
        self.screen = screen
        self.sketched_value = 0
        self.selected = False

    def set_cell_value(self, value):
        self.value = value

    def set_sketched_value(self, value):
        self.sketched_value = value

    def draw(self, x, y, width, height):

        font = pygame.font.Font(None, 40)
        small_font = pygame.font.Font(None, 25)


        cell_rect = pygame.Rect(x, y, width, height)
        pygame.draw.rect(self.screen, (255, 255, 255), cell_rect)
        pygame.draw.rect(self.screen, (200, 200, 200), cell_rect, 1)


        if self.selected:
            pygame.draw.rect(self.screen, (255, 0, 0), cell_rect, 3)


        if self.value != 0:

            color = (0, 0, 0) if self.original_value != 0 else (0, 0, 255)
            text = font.render(str(self.value), True, color)
            text_rect = text.get_rect(center=(x + width // 2, y + height // 2))
            self.screen.blit(text, text_rect)


        elif self.sketched_value != 0:
            text = small_font.render(str(self.sketched_value), True, (128, 128, 128))
            self.screen.blit(text, (x + 5, y + 5))


class Board:
    def __init__(self, width, height, screen, difficulty):
        self.width = width
        self.height = height
        self.screen = screen
        self.difficulty = difficulty


        removed_map = {"easy": 30, "medium": 40, "hard": 50}
        removed_cells = removed_map.get(difficulty.lower(), 30)


        self.generated_board = generate_sudoku(9, removed_cells)


        self.cells = [
            [Cell(self.generated_board[r][c], r, c, screen) for c in range(9)]
            for r in range(9)
        ]

        self.selected_cell = None

    def draw(self):
        cell_size = self.width // 9


        for r in range(9):
            for c in range(9):
                self.cells[r][c].draw(c * cell_size, r * cell_size, cell_size, cell_size)


        for i in range(10):
            line_width = 4 if i % 3 == 0 else 1

            pygame.draw.line(self.screen, (0, 0, 0), (i * cell_size, 0), (i * cell_size, self.height), line_width)

            pygame.draw.line(self.screen, (0, 0, 0), (0, i * cell_size), (self.width, i * cell_size), line_width)

    def select(self, row, col):

        if self.selected_cell:
            prev_r, prev_c = self.selected_cell
            self.cells[prev_r][prev_c].selected = False


        self.selected_cell = (row, col)
        self.cells[row][col].selected = True

    def click(self, x, y):

        if x < self.width and y < self.height:
            cell_size = self.width // 9
            row = y // cell_size
            col = x // cell_size
            return row, col
        return None

    def clear(self):
        if self.selected_cell:
            r, c = self.selected_cell

            if self.cells[r][c].original_value == 0:
                self.cells[r][c].set_cell_value(0)
                self.cells[r][c].set_sketched_value(0)

    def sketch(self, value):
        if self.selected_cell:
            r, c = self.selected_cell
            if self.cells[r][c].original_value == 0:
                self.cells[r][c].set_sketched_value(value)

    def place_number(self, value):
        if self.selected_cell:
            r, c = self.selected_cell
            if self.cells[r][c].original_value == 0:
                self.cells[r][c].set_cell_value(value)
                self.cells[r][c].set_sketched_value(0)

    def reset_to_original(self):
        for r in range(9):
            for c in range(9):
                if self.cells[r][c].original_value == 0:
                    self.cells[r][c].set_cell_value(0)
                    self.cells[r][c].set_sketched_value(0)

    def is_full(self):
        for r in range(9):
            for c in range(9):
                if self.cells[r][c].value == 0:
                    return False
        return True

    def update_board(self):
        return [[self.cells[r][c].value for c in range(9)] for r in range(9)]

    def find_empty(self):
        for r in range(9):
            for c in range(9):
                if self.cells[r][c].value == 0:
                    return r, c
        return None

    def check_board(self):
        board = self.update_board()

        for i in range(9):
            if sorted([board[i][j] for j in range(9)]) != list(range(1, 10)):
                return False
            if sorted([board[j][i] for j in range(9)]) != list(range(1, 10)):
                return False

        for box_r in range(0, 9, 3):
            for box_c in range(0, 9, 3):
                box_vals = []
                for r in range(box_r, box_r + 3):
                    for c in range(box_c, box_c + 3):
                        box_vals.append(board[r][c])
                if sorted(box_vals) != list(range(1, 10)):
                    return False
        return True

