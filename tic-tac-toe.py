import pygame
import sys

# Initialize pygame
pygame.init()

# Screen settings
WIDTH, HEIGHT = 400, 450
GRID_SIZE = WIDTH // 3
LINE_COLOR = (0, 0, 0)
BG_COLOR = (255, 255, 255)
X_COLOR = (255, 0, 0)
O_COLOR = (0, 0, 255)
HIGHLIGHT_COLOR = (0, 200, 0)  # Green for highlighting winner

# Set up the display
win = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Tic-Tac-Toe")

# Tic-Tac-Toe board
board = [["" for _ in range(3)] for _ in range(3)]
player = "X"
game_over = False
winner = None


# Function to draw grid
def draw_grid():
    win.fill(BG_COLOR)

    for i in range(1, 3):
        pygame.draw.line(win, LINE_COLOR, (i * GRID_SIZE, 50), (i * GRID_SIZE, HEIGHT), 3)
        pygame.draw.line(win, LINE_COLOR, (0, i * GRID_SIZE + 50), (WIDTH, i * GRID_SIZE + 50), 3)

    font = pygame.font.SysFont("Arial", 24)
    turn_text = font.render(f"Turn: {player}", True, LINE_COLOR)
    win.blit(turn_text, (WIDTH // 2 - 50, 10))


# Function to draw Xs and Os properly centered
def draw_symbols():
    for row in range(3):
        for col in range(3):
            center_x = col * GRID_SIZE + GRID_SIZE // 2
            center_y = row * GRID_SIZE + GRID_SIZE // 2 + 50
            if board[row][col] == "X":
                pygame.draw.line(win, X_COLOR, (center_x - 30, center_y - 30), (center_x + 30, center_y + 30), 5)
                pygame.draw.line(win, X_COLOR, (center_x + 30, center_y - 30), (center_x - 30, center_y + 30), 5)
            elif board[row][col] == "O":
                pygame.draw.circle(win, O_COLOR, (center_x, center_y), 30, 5)


# Check win condition
def check_win():
    global game_over, winner
    for row in range(3):
        if board[row][0] == board[row][1] == board[row][2] and board[row][0] != "":
            game_over = True
            winner = board[row][0]
            return row, "row"

    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] and board[0][col] != "":
            game_over = True
            winner = board[0][col]
            return col, "col"

    if board[0][0] == board[1][1] == board[2][2] and board[0][0] != "":
        game_over = True
        winner = board[0][0]
        return 0, "diag_main"

    if board[0][2] == board[1][1] == board[2][0] and board[0][2] != "":
        game_over = True
        winner = board[0][2]
        return 0, "diag_anti"

    if all(board[row][col] != "" for row in range(3) for col in range(3)):
        game_over = True
        winner = "Draw"

    return None


# Draw winning line with highlighted result
def draw_winning_line(result):
    if result:
        font = pygame.font.SysFont("Arial", 30, bold=True)
        if winner == "Draw":
            text = font.render("It's a Draw!", True, (255, 140, 0))  # Orange for draw result
        else:
            text = font.render(f"{winner} Wins!", True, HIGHLIGHT_COLOR)  # Green for winner highlight
        win.blit(text, (WIDTH // 2 - 70, HEIGHT // 2 - 20))

        row_or_col, kind = result
        if kind == "row":
            pygame.draw.line(win, HIGHLIGHT_COLOR, (20, row_or_col * GRID_SIZE + GRID_SIZE // 2 + 50),
                             (WIDTH - 20, row_or_col * GRID_SIZE + GRID_SIZE // 2 + 50), 6)
        elif kind == "col":
            pygame.draw.line(win, HIGHLIGHT_COLOR, (row_or_col * GRID_SIZE + GRID_SIZE // 2, 70),
                             (row_or_col * GRID_SIZE + GRID_SIZE // 2, HEIGHT - 20), 6)
        elif kind == "diag_main":
            pygame.draw.line(win, HIGHLIGHT_COLOR, (20, 70), (WIDTH - 20, HEIGHT - 20), 6)
        elif kind == "diag_anti":
            pygame.draw.line(win, HIGHLIGHT_COLOR, (WIDTH - 20, 70), (20, HEIGHT - 20), 6)



# Reset board
def reset_game():
    global board, player, game_over, winner
    board = [["" for _ in range(3)] for _ in range(3)]
    player = "X"
    game_over = False
    winner = None


# Game loop
running = True
while running:
    draw_grid()
    draw_symbols()

    result = check_win()
    if game_over:
        draw_winning_line(result)

        # Restart button
        font = pygame.font.SysFont("Arial", 24)
        restart_text = font.render("Click to Restart", True, (0, 0, 0))
        restart_rect = restart_text.get_rect(center=(WIDTH // 2, HEIGHT - 30))
        win.blit(restart_text, restart_rect)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if game_over and event.type == pygame.MOUSEBUTTONDOWN:
            if restart_rect.collidepoint(event.pos):
                reset_game()

        if not game_over and event.type == pygame.MOUSEBUTTONDOWN:
            x, y = event.pos
            if y > 50:
                row, col = (y - 50) // GRID_SIZE, x // GRID_SIZE

                if board[row][col] == "":
                    board[row][col] = player
                    player = "O" if player == "X" else "X"

    pygame.display.update()

pygame.quit()