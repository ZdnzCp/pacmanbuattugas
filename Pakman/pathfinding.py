"""
pathfinding.py
Implementasi algoritma A* (A-Star) untuk pathfinding NPC (ghost).

Ghost menggunakan A* untuk menghitung jalur tercepat dari posisinya
saat ini menuju posisi target (biasanya posisi Pac-Man saat state CHASE,
atau titik sudut maze saat state SCATTER).
"""

import heapq
from constants import MAZE, ROWS, COLS


def is_walkable(x, y):
    """Cek apakah koordinat grid (x, y) adalah jalur (bukan dinding)."""
    if 0 <= y < ROWS and 0 <= x < COLS:
        return MAZE[y][x] != "#"
    return False


def heuristic(a, b):
    """Heuristic Manhattan distance untuk A*."""
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def get_neighbors(node):
    x, y = node
    candidates = [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]
    return [c for c in candidates if is_walkable(*c)]


def a_star(start, goal):
    """
    Mencari jalur terpendek dari start ke goal menggunakan algoritma A*.
    Return: list koordinat [(x1,y1), (x2,y2), ...] dari langkah SETELAH start
            menuju goal. Jika tidak ada jalur, return list kosong.
    """
    if start == goal:
        return []

    open_set = []
    heapq.heappush(open_set, (0, start))

    came_from = {}
    g_score = {start: 0}
    f_score = {start: heuristic(start, goal)}

    visited = set()

    while open_set:
        _, current = heapq.heappop(open_set)

        if current == goal:
            # Rekonstruksi jalur dari goal balik ke start
            path = []
            while current in came_from:
                path.append(current)
                current = came_from[current]
            path.reverse()
            return path

        if current in visited:
            continue
        visited.add(current)

        for neighbor in get_neighbors(current):
            tentative_g = g_score[current] + 1
            if neighbor not in g_score or tentative_g < g_score[neighbor]:
                came_from[neighbor] = current
                g_score[neighbor] = tentative_g
                f_score[neighbor] = tentative_g + heuristic(neighbor, goal)
                heapq.heappush(open_set, (f_score[neighbor], neighbor))

    return []  # tidak ditemukan jalur
