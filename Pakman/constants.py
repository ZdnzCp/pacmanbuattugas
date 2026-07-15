"""
constants.py
Konfigurasi dasar game: ukuran, warna, kecepatan, dan layout maze.
"""

TILE_SIZE = 28          # ukuran 1 kotak grid dalam pixel
FPS = 60

# Layout maze: '#' = dinding, '.' = jalan + dot (makanan), ' ' = jalan tanpa dot
MAZE = [
    "###################",
    "#........#........#",
    "#.##.###.#.###.##.#",
    "#.................#",
    "#.##.#.#####.#.##.#",
    "#....#...#...#....#",
    "####.#.#.#.#.#.####",
    "#....#...#...#....#",
    "#.##.#.#####.#.##.#",
    "#.................#",
    "#.##.###.#.###.##.#",
    "#........#........#",
    "###################",
]

ROWS = len(MAZE)
COLS = len(MAZE[0])

SCREEN_WIDTH = COLS * TILE_SIZE
SCREEN_HEIGHT = ROWS * TILE_SIZE + 60  # +60 untuk area skor di atas

# Warna (R, G, B)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
YELLOW = (255, 255, 0)
BLUE = (33, 33, 222)
RED = (220, 40, 40)
PINK = (255, 140, 200)
FRIGHTENED_COLOR = (100, 150, 255)
DOT_COLOR = (255, 200, 150)

# Kecepatan gerak (dalam satuan "tile per detik", diatur oleh timer pindah tile)
PLAYER_MOVE_DELAY = 0.15   # detik per 1 tile pindah
GHOST_MOVE_DELAY = 0.18    # ghost sedikit lebih lambat dari player

# Durasi FSM ghost (detik)
SCATTER_DURATION = 6
CHASE_DURATION = 10

# Titik pojok (sudut) untuk tujuan state SCATTER masing-masing ghost
SCATTER_TARGETS = [
    (1, 1),                 # ghost 1 -> pojok kiri atas
    (COLS - 2, ROWS - 2),   # ghost 2 -> pojok kanan bawah
]

# Posisi awal
PLAYER_START = (9, 6)
GHOST_STARTS = [(1, 1), (COLS - 2, 1)]

# Posisi power pellet (dot besar). Kalau dimakan, semua ghost masuk state FRIGHTENED.
POWER_PELLETS = [(1, 11), (COLS - 2, 11)]
FRIGHTENED_DURATION = 6.0
