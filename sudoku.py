import pygame
import sys

from sudoku_board import Board  # 假设你把上面 Cell 和 Board 的代码保存在了 sudoku_board.py 中

# 初始化pygame
pygame.init()

# 窗口常量设置
WIDTH, HEIGHT = 540, 600     # 上面540x540留给棋盘，下方60px留给按钮
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Sudoku")

# 颜色定义
BG_COLOR = (245, 245, 245)
BUTTON_COLOR = (215, 115, 50)
BUTTON_HOVER_COLOR = (235, 135, 70)
TEXT_COLOR = (0, 0, 0)
WHITE = (255, 255, 255)

# 字体定义
FONT_LARGE = pygame.font.Font(None, 60)
FONT_MEDIUM = pygame.font.Font(None, 40)
FONT_SMALL = pygame.font.Font(None, 30)


def draw_button(screen, text, x, y, width, height, active=False):
    """绘制按钮的辅助函数"""
    mouse_pos = pygame.mouse.get_pos()
    rect = pygame.Rect(x, y, width, height)

    # 如果 active 为 True，或者鼠标悬停在上面，就使用悬停颜色
    if active or rect.collidepoint(mouse_pos):
        color = BUTTON_HOVER_COLOR
    else:
        color = BUTTON_COLOR

    pygame.draw.rect(screen, color, rect, border_radius=5)
    pygame.draw.rect(screen, (100, 50, 20), rect, 2, border_radius=5)  # 边框

    text_surf = FONT_MEDIUM.render(text, True, WHITE)
    text_rect = text_surf.get_rect(center=rect.center)
    screen.blit(text_surf, text_rect)
    return rect


def start_screen(screen):
    """游戏开始界面：选择难度"""
    while True:
        screen.fill(BG_COLOR)

        # 标题
        title = FONT_LARGE.render("Welcome to Sudoku", True, TEXT_COLOR)
        title_rect = title.get_rect(center=(WIDTH // 2, 150))
        screen.blit(title, title_rect)

        subtitle = FONT_MEDIUM.render("Select Game Mode:", True, TEXT_COLOR)
        sub_rect = subtitle.get_rect(center=(WIDTH // 2, 250))
        screen.blit(subtitle, sub_rect)

        # 难度按钮
        easy_btn = draw_button(screen, "EASY", 50, 350, 120, 50)
        medium_btn = draw_button(screen, "MEDIUM", 210, 350, 120, 50)
        hard_btn = draw_button(screen, "HARD", 370, 350, 120, 50)

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if easy_btn.collidepoint(event.pos):
                    return "easy"
                elif medium_btn.collidepoint(event.pos):
                    return "medium"
                elif hard_btn.collidepoint(event.pos):
                    return "hard"


def end_screen(screen, won):
    """游戏结束界面：胜利或失败"""
    while True:
        screen.fill(BG_COLOR)

        message = "Game Won!" if won else "Game Over :("
        text = FONT_LARGE.render(message, True, TEXT_COLOR)
        text_rect = text.get_rect(center=(WIDTH // 2, 200))
        screen.blit(text, text_rect)

        # 按钮：胜利显示 EXIT，失败显示 RESTART
        btn_text = "EXIT" if won else "RESTART"
        action_btn = draw_button(screen, btn_text, WIDTH // 2 - 60, 350, 120, 50)

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if action_btn.collidepoint(event.pos):
                    return "exit" if won else "restart"


def main():
    while True:
        # 1. 游戏开始界面，获取选择的难度
        difficulty = start_screen(SCREEN)

        # 2. 初始化棋盘 (棋盘高度 540，下方留 60 给操作按钮)
        board = Board(540, 540, SCREEN, difficulty)

        game_over = False
        won = False

        # 3. 游戏进行循环
        while not game_over:
            SCREEN.fill(BG_COLOR)

            # 绘制数独网格和格子
            board.draw()

            # 绘制底部操作按钮 (Reset, Restart, Exit)
            reset_btn = draw_button(SCREEN, "RESET", 40, 545, 120, 45)
            restart_btn = draw_button(SCREEN, "RESTART", 210, 545, 120, 45)
            exit_btn = draw_button(SCREEN, "EXIT", 380, 545, 120, 45)

            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                # 鼠标点击事件
                if event.type == pygame.MOUSEBUTTONDOWN:
                    x, y = event.pos
                    # 点击在棋盘区域内
                    if y < 540:
                        clicked_cell = board.click(x, y)
                        if clicked_cell:
                            board.select(clicked_cell[0], clicked_cell[1])
                    # 点击在底部按钮区域
                    elif 545 <= y <= 590:
                        if reset_btn.collidepoint(event.pos):
                            board.reset_to_original()
                        elif restart_btn.collidepoint(event.pos):
                            game_over = True
                            won = None  # 标记直接回到开始界面
                        elif exit_btn.collidepoint(event.pos):
                            pygame.quit()
                            sys.exit()

                # 键盘输入事件
                if event.type == pygame.KEYDOWN:
                    if board.selected_cell:
                        r, c = board.selected_cell
                        # 数字键 1-9 或小键盘 1-9 输入草稿
                        if event.key in [pygame.K_1, pygame.K_2, pygame.K_3, pygame.K_4, pygame.K_5, pygame.K_6,
                                         pygame.K_7, pygame.K_8, pygame.K_9]:
                            val = event.key - pygame.K_0
                            board.sketch(val)
                        elif event.key in [pygame.K_KP1, pygame.K_KP2, pygame.K_KP3, pygame.K_KP4, pygame.K_KP5,
                                           pygame.K_KP6, pygame.K_KP7, pygame.K_KP8, pygame.K_KP9]:
                            val = event.key - pygame.K_KP1 + 1
                            board.sketch(val)

                        # 回车键确认填入数字
                        elif event.key == pygame.K_RETURN or event.key == pygame.K_KP_ENTER:
                            if board.cells[r][c].sketched_value != 0:
                                sketched = board.cells[r][c].sketched_value
                                board.place_number(sketched)

                                # 检查棋盘是否填满
                                if board.is_full():
                                    if board.check_board():
                                        won = True
                                    else:
                                        won = False
                                    game_over = True

                        # 退格或Delete键清空当前格子
                        elif event.key == pygame.K_BACKSPACE or event.key == pygame.K_DELETE:
                            board.clear()

                        # 方向键移动光标
                        elif event.key == pygame.K_UP and r > 0:
                            board.select(r - 1, c)
                        elif event.key == pygame.K_DOWN and r < 8:
                            board.select(r + 1, c)
                        elif event.key == pygame.K_LEFT and c > 0:
                            board.select(r, c - 1)
                        elif event.key == pygame.K_RIGHT and c < 8:
                            board.select(r, c + 1)

        # 如果不是中途点 Restart，则进入结算画面
        if won is not None:
            action = end_screen(SCREEN, won)
            if action == "exit":
                pygame.quit()
                sys.exit()


if __name__ == "__main__":
    main()
