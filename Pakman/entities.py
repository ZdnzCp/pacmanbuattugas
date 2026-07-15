"""
entities.py
Berisi class Player (Pac-Man) dan Ghost (NPC dengan AI).

AI Ghost menggunakan 2 teknik sekaligus:
1. Finite State Machine (FSM) -> mengatur "mode" perilaku ghost:
   - SCATTER    : ghost menuju sudut mazenya sendiri (menghindar)
   - CHASE      : ghost mengejar posisi Pac-Man
   - FRIGHTENED : ghost lari menjauhi Pac-Man (dipicu saat Pac-Man makan power dot)
2. A* Pathfinding -> menghitung jalur nyata di dalam maze untuk state
   SCATTER dan CHASE, sehingga ghost tidak menabrak dinding dan benar-benar
   "mencari jalan" menuju targetnya.
"""

import random
from constants import (
    MAZE, ROWS, COLS, TILE_SIZE,
    PLAYER_MOVE_DELAY, GHOST_MOVE_DELAY,
    SCATTER_DURATION, CHASE_DURATION,
)
from pathfinding import a_star, is_walkable


class Player:
    def __init__(self, start_pos):
        self.grid_x, self.grid_y = start_pos
        self.direction = (0, 0)
        self.next_direction = (0, 0)
        self.move_timer = 0.0
        self.score = 0

    def set_direction(self, dx, dy):
        """Dipanggil saat player menekan tombol arah."""
        self.next_direction = (dx, dy)

    def update(self, dt, dots):
        self.move_timer += dt
        if self.move_timer < PLAYER_MOVE_DELAY:
            return
        self.move_timer = 0.0

        # Coba pakai arah baru dulu (biar belokan terasa responsif)
        nx, ny = self.grid_x + self.next_direction[0], self.grid_y + self.next_direction[1]
        if is_walkable(nx, ny):
            self.direction = self.next_direction
        else:
            nx, ny = self.grid_x + self.direction[0], self.grid_y + self.direction[1]

        if is_walkable(nx, ny):
            self.grid_x, self.grid_y = nx, ny

        # Makan dot kalau ada di posisi sekarang
        pos = (self.grid_x, self.grid_y)
        if pos in dots:
            dots.remove(pos)
            self.score += 10

    def pixel_pos(self):
        return (self.grid_x * TILE_SIZE + TILE_SIZE // 2,
                self.grid_y * TILE_SIZE + 60 + TILE_SIZE // 2)


class Ghost:
    """
    NPC Ghost dengan AI berbasis FSM + A* Pathfinding.

    State FSM:
        SCATTER    -> jalan menuju titik sudut (corner_target) memakai A*
        CHASE      -> jalan mengejar posisi player memakai A*
        FRIGHTENED -> jalan menjauhi player (dihitung manual, bukan A*)
    """

    def __init__(self, start_pos, color, corner_target):
        self.grid_x, self.grid_y = start_pos
        self.color = color
        self.corner_target = corner_target

        self.state = "SCATTER"
        self.state_timer = 0.0

        self.path = []          # hasil A*, list koordinat menuju target
        self.move_timer = 0.0
        self.frightened_timer = 0.0

    # ---------- FSM CORE ----------
    def set_frightened(self, duration=6.0):
        """Dipicu dari luar (misalnya saat player makan power pellet)."""
        self.state = "FRIGHTENED"
        self.frightened_timer = duration
        self.path = []  # buang path lama, FRIGHTENED pakai logika sendiri

    def _update_fsm(self, dt):
        """Mengatur transisi antar state berdasarkan timer (FSM)."""
        if self.state == "FRIGHTENED":
            self.frightened_timer -= dt
            if self.frightened_timer <= 0:
                self.state = "SCATTER"
                self.state_timer = 0.0
                self.path = []
            return

        self.state_timer += dt
        if self.state == "SCATTER" and self.state_timer >= SCATTER_DURATION:
            self.state = "CHASE"
            self.state_timer = 0.0
            self.path = []
        elif self.state == "CHASE" and self.state_timer >= CHASE_DURATION:
            self.state = "SCATTER"
            self.state_timer = 0.0
            self.path = []

    # ---------- MOVEMENT ----------
    def _next_step_away_from(self, target):
        """Untuk state FRIGHTENED: pilih langkah valid yang MENJAUHI target."""
        best = None
        best_dist = -1
        for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            nx, ny = self.grid_x + dx, self.grid_y + dy
            if is_walkable(nx, ny):
                dist = abs(nx - target[0]) + abs(ny - target[1])
                if dist > best_dist:
                    best_dist = dist
                    best = (nx, ny)
        return best

    def update(self, dt, player_pos):
        self._update_fsm(dt)

        self.move_timer += dt
        if self.move_timer < GHOST_MOVE_DELAY:
            return
        self.move_timer = 0.0

        if self.state == "FRIGHTENED":
            step = self._next_step_away_from(player_pos)
            if step:
                self.grid_x, self.grid_y = step
            return

        # Tentukan target sesuai state FSM
        target = player_pos if self.state == "CHASE" else self.corner_target

        # Hitung ulang jalur A* kalau path kosong atau target berubah signifikan
        if not self.path:
            self.path = a_star((self.grid_x, self.grid_y), target)

        if self.path:
            self.grid_x, self.grid_y = self.path.pop(0)
        else:
            # Tidak ada jalur ditemukan -> gerak acak sebagai fallback
            options = [(self.grid_x + dx, self.grid_y + dy)
                       for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]
                       if is_walkable(self.grid_x + dx, self.grid_y + dy)]
            if options:
                self.grid_x, self.grid_y = random.choice(options)

    def pixel_pos(self):
        return (self.grid_x * TILE_SIZE + TILE_SIZE // 2,
                self.grid_y * TILE_SIZE + 60 + TILE_SIZE // 2)
