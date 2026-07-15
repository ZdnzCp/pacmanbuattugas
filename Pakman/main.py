"""
main.py
Game utama: "Pac-Man Sederhana dengan Ghost AI (FSM + A* Pathfinding)"

Cara main:
    - AWSD untuk gerak (atas/bawah/kiri/kanan)
    - Makan semua titik (dot) untuk menang
    - Hindari ghost merah & pink, kecuali sedang FRIGHTENED (warna biru) -> boleh disentuh
    - R untuk restart setelah game over / menang

AI yang digunakan (sesuai tugas):
    1. Finite State Machine (FSM) -> mengatur mode ghost: SCATTER, CHASE, FRIGHTENED
    2. A* Pathfinding             -> menghitung jalur nyata ghost menuju target
       (posisi player saat CHASE, sudut maze saat SCATTER)
"""

import sys
import pygame

from constants import (
    MAZE, ROWS, COLS, TILE_SIZE, FPS,
    SCREEN_WIDTH, SCREEN_HEIGHT,
    BLACK, WHITE, YELLOW, BLUE, RED, PINK, FRIGHTENED_COLOR, DOT_COLOR,
    PLAYER_START, GHOST_STARTS, SCATTER_TARGETS,
    POWER_PELLETS, FRIGHTENED_DURATION,
)
from entities import Player, Ghost
from assets import Assets


def build_dots():
    """Bangun set semua posisi dot biasa (bukan wall, bukan power pellet)."""
    dots = set()
    for y, row in enumerate(MAZE):
        for x, ch in enumerate(row):
            if ch == "." and (x, y) not in POWER_PELLETS:
                dots.add((x, y))
    return dots


def draw_maze(screen, assets):
    for y, row in enumerate(MAZE):
        for x, ch in enumerate(row):
            if ch == "#":
                px, py = x * TILE_SIZE, y * TILE_SIZE + 60
                if assets.wall:
                    screen.blit(assets.wall, (px, py))
                else:
                    rect = pygame.Rect(px, py, TILE_SIZE, TILE_SIZE)
                    pygame.draw.rect(screen, BLUE, rect)


def draw_dots(screen, dots, power_pellets, assets):
    for (x, y) in dots:
        cx = x * TILE_SIZE + TILE_SIZE // 2
        cy = y * TILE_SIZE + 60 + TILE_SIZE // 2
        if assets.dot:
            screen.blit(assets.dot, assets.dot.get_rect(center=(cx, cy)))
        else:
            pygame.draw.circle(screen, DOT_COLOR, (cx, cy), 3)
    for (x, y) in power_pellets:
        cx = x * TILE_SIZE + TILE_SIZE // 2
        cy = y * TILE_SIZE + 60 + TILE_SIZE // 2
        if assets.power_pellet:
            screen.blit(assets.power_pellet, assets.power_pellet.get_rect(center=(cx, cy)))
        else:
            pygame.draw.circle(screen, DOT_COLOR, (cx, cy), 7)


def draw_player(screen, player, assets):
    cx, cy = player.pixel_pos()
    if assets.player:
        sprite = assets.player
        if player.direction[0] < 0 and assets.player_left:
            sprite = assets.player_left
        screen.blit(sprite, sprite.get_rect(center=(cx, cy)))
    else:
        pygame.draw.circle(screen, YELLOW, (cx, cy), TILE_SIZE // 2 - 2)


def draw_ghost(screen, ghost, assets):
    cx, cy = ghost.pixel_pos()

    sprite = None
    if ghost.state == "FRIGHTENED":
        sprite = assets.ghost_frightened
    elif ghost.color == RED:
        sprite = assets.ghost_red
    else:
        sprite = assets.ghost_pink

    if sprite:
        screen.blit(sprite, sprite.get_rect(center=(cx, cy)))
    else:
        color = FRIGHTENED_COLOR if ghost.state == "FRIGHTENED" else ghost.color
        pygame.draw.circle(screen, color, (cx, cy), TILE_SIZE // 2 - 2)

    # tampilkan label state kecil di atas ghost (buat memudahkan demo/penilaian)
    font = pygame.font.SysFont("consolas", 12)
    label = font.render(ghost.state, True, WHITE)
    screen.blit(label, (cx - label.get_width() // 2, cy - TILE_SIZE))


def reset_game():
    player = Player(PLAYER_START)
    ghosts = [
        Ghost(GHOST_STARTS[0], RED, SCATTER_TARGETS[0]),
        Ghost(GHOST_STARTS[1], PINK, SCATTER_TARGETS[1]),
    ]
    dots = build_dots()
    power_pellets = set(POWER_PELLETS)
    return player, ghosts, dots, power_pellets


def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Pac-Man Sederhana - Ghost AI (FSM + A*)")
    clock = pygame.time.Clock()
    font = pygame.font.SysFont("consolas", 22)
    big_font = pygame.font.SysFont("consolas", 36)

    assets = Assets()
    background = None
    if assets.background:
        background = pygame.transform.smoothscale(assets.background, (SCREEN_WIDTH, SCREEN_HEIGHT))

    player, ghosts, dots, power_pellets = reset_game()
    game_state = "PLAYING"  # PLAYING, WIN, GAMEOVER

    running = True
    while running:
        dt = clock.tick(FPS) / 1000.0

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    player, ghosts, dots, power_pellets = reset_game()
                    game_state = "PLAYING"
                elif game_state == "PLAYING":
                    if event.key == pygame.K_w or event.key == pygame.K_UP:
                        player.set_direction(0, -1)
                    elif event.key == pygame.K_s or event.key == pygame.K_DOWN:
                        player.set_direction(0, 1)
                    elif event.key == pygame.K_a or event.key == pygame.K_LEFT:
                        player.set_direction(-1, 0)
                    elif event.key == pygame.K_d or event.key == pygame.K_RIGHT:
                        player.set_direction(1, 0)

        if game_state == "PLAYING":
            player.update(dt, dots)

            # Makan power pellet -> semua ghost jadi FRIGHTENED (bagian dari FSM)
            ppos = (player.grid_x, player.grid_y)
            if ppos in power_pellets:
                power_pellets.remove(ppos)
                for g in ghosts:
                    g.set_frightened(FRIGHTENED_DURATION)

            for ghost in ghosts:
                ghost.update(dt, (player.grid_x, player.grid_y))

            # Cek kolisi player vs ghost
            for ghost in ghosts:
                if (ghost.grid_x, ghost.grid_y) == (player.grid_x, player.grid_y):
                    if ghost.state == "FRIGHTENED":
                        # ghost "dimakan" -> reset ke posisi awal, balik SCATTER
                        ghost.grid_x, ghost.grid_y = ghost.corner_target
                        ghost.state = "SCATTER"
                        ghost.state_timer = 0.0
                        player.score += 200
                    else:
                        game_state = "GAMEOVER"

            if not dots and not power_pellets:
                game_state = "WIN"

        # ---------- DRAW ----------
        if background:
            screen.blit(background, (0, 0))
        else:
            screen.fill(BLACK)
        draw_maze(screen, assets)
        draw_dots(screen, dots, power_pellets, assets)
        draw_player(screen, player, assets)
        for ghost in ghosts:
            draw_ghost(screen, ghost, assets)

        score_text = font.render(f"Score: {player.score}", True, WHITE)
        screen.blit(score_text, (10, 15))

        if game_state == "GAMEOVER":
            msg = big_font.render("GAME OVER - Tekan R", True, RED)
            screen.blit(msg, (SCREEN_WIDTH // 2 - msg.get_width() // 2, SCREEN_HEIGHT // 2))
        elif game_state == "WIN":
            msg = big_font.render("MENANG! - Tekan R", True, YELLOW)
            screen.blit(msg, (SCREEN_WIDTH // 2 - msg.get_width() // 2, SCREEN_HEIGHT // 2))

        pygame.display.flip()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
