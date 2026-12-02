import pygame
from sudoku_generator import generate_sudoku

class Cell:
    def __init__(self, value, row, col, screen):
        self.value = value
        self.original_value = value  # 记录初始值，用于判断是否为题目给定的数字（不可编辑）
        self.row = row
        self.col = col
        self.screen = screen
        self.sketched_value = 0  # 用户输入的草稿值
        self.selected = False  # 是否被选中

    def set_cell_value(self, value):
        self.value = value

    def set_sketched_value(self, value):
        self.sketched_value = value

    def draw(self, x, y, width, height):
        # 设置字体
        font = pygame.font.Font(None, 40)
        small_font = pygame.font.Font(None, 25)

        # 绘制单元格背景与边界
        cell_rect = pygame.Rect(x, y, width, height)
        pygame.draw.rect(self.screen, (255, 255, 255), cell_rect)
        pygame.draw.rect(self.screen, (200, 200, 200), cell_rect, 1)

        # 如果当前格子被选中，绘制红色边框
        if self.selected:
            pygame.draw.rect(self.screen, (255, 0, 0), cell_rect, 3)

        # 绘制正式填入的数值
        if self.value != 0:
            # 初始给定的数字用黑色，用户填入的数字用蓝色
            color = (0, 0, 0) if self.original_value != 0 else (0, 0, 255)
            text = font.render(str(self.value), True, color)
            text_rect = text.get_rect(center=(x + width // 2, y + height // 2))
            self.screen.blit(text, text_rect)

        # 如果没有正式数值，但有草稿值，绘制在左上角
        elif self.sketched_value != 0:
            text = small_font.render(str(self.sketched_value), True, (128, 128, 128))
            self.screen.blit(text, (x + 5, y + 5))


class Board:
    def __init__(self, width, height, screen, difficulty):
        self.width = width
        self.height = height
        self.screen = screen
        self.difficulty = difficulty

        # 根据难度设定挖空数量
        removed_map = {"easy": 30, "medium": 40, "hard": 50}
        removed_cells = removed_map.get(difficulty.lower(), 30)

        # 生成数独棋盘
        self.generated_board = generate_sudoku(9, removed_cells)

        # 初始化 81 个 Cell 对象
        self.cells = [
            [Cell(self.generated_board[r][c], r, c, screen) for c in range(9)]
            for r in range(9)
        ]

        self.selected_cell = None  # 记录当前选中的坐标 (row, col)

    def draw(self):
        cell_size = self.width // 9

        # 绘制每个单元格
        for r in range(9):
            for c in range(9):
                self.cells[r][c].draw(c * cell_size, r * cell_size, cell_size, cell_size)

        # 绘制 3x3 宫格的粗网格线
        for i in range(10):
            line_width = 4 if i % 3 == 0 else 1
            # 垂直线
            pygame.draw.line(self.screen, (0, 0, 0), (i * cell_size, 0), (i * cell_size, self.height), line_width)
            # 水平线
            pygame.draw.line(self.screen, (0, 0, 0), (0, i * cell_size), (self.width, i * cell_size), line_width)

    def select(self, row, col):
        # 取消之前选中格子的状态
        if self.selected_cell:
            prev_r, prev_c = self.selected_cell
            self.cells[prev_r][prev_c].selected = False

        # 选中新格子
        self.selected_cell = (row, col)
        self.cells[row][col].selected = True

    def click(self, x, y):
        # 检查点击是否在棋盘范围内
        if x < self.width and y < self.height:
            cell_size = self.width // 9
            row = y // cell_size
            col = x // cell_size
            return row, col
        return None

    def clear(self):
        if self.selected_cell:
            r, c = self.selected_cell
            # 只能清除用户自己填写的格子（original_value 为 0）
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
                self.cells[r][c].set_sketched_value(0)  # 填入数字后清空草稿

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
        # 验证每一行、每一列及每个 3x3 宫格是否完全正确填满 1-9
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

