"""
assets.py
Modul untuk load gambar/sprite milik sendiri.

Cara pakai:
    Taruh file gambar (PNG, disarankan background transparan) di folder assets/
    dengan nama file SESUAI daftar di bawah. Kalau file tidak ditemukan,
    game otomatis fallback ke bentuk shape sederhana (lingkaran/kotak warna)
    supaya tetap bisa dijalankan.

Daftar file yang dibaca (semua opsional):
    assets/player.png          -> sprite Pac-Man
    assets/ghost_red.png       -> sprite ghost 1 (mode normal)
    assets/ghost_pink.png      -> sprite ghost 2 (mode normal)
    assets/ghost_frightened.png-> sprite ghost saat state FRIGHTENED (dipakai untuk semua ghost)
    assets/wall.png            -> tekstur dinding (di-tile berulang)
    assets/dot.png             -> sprite dot kecil
    assets/power_pellet.png    -> sprite power pellet (dot besar)
    assets/background.png      -> background di belakang maze (opsional)

Ukuran ideal gambar: persegi, disarankan 28x28 px atau kelipatannya
(otomatis di-scale ke TILE_SIZE oleh kode ini, jadi ukuran asli bebas).
"""

import os
import pygame
from constants import TILE_SIZE

ASSET_DIR = os.path.join(os.path.dirname(__file__), "assets")


def _load(filename, size=None):
    """
    Coba load 1 file gambar. Return None kalau file tidak ada/gagal dibaca,
    supaya kode pemanggil bisa fallback ke shape.
    """
    path = os.path.join(ASSET_DIR, filename)
    if not os.path.isfile(path):
        return None
    try:
        img = pygame.image.load(path).convert_alpha()
        if size:
            img = pygame.transform.smoothscale(img, size)
        return img
    except pygame.error as e:
        print(f"[assets] Gagal load '{filename}': {e}")
        return None


class Assets:
    """Kumpulan semua sprite yang sudah diload. Field bernilai None kalau file tidak ada."""

    def __init__(self):
        tile = (TILE_SIZE, TILE_SIZE)
        self.player = _load("player.png", tile)
        self.player_left = pygame.transform.flip(self.player, True, False) if self.player else None
        self.ghost_red = _load("ghost_red.png", tile)
        self.ghost_pink = _load("ghost_pink.png", tile)
        self.ghost_frightened = _load("ghost_frightened.png", tile)
        self.wall = _load("wall.png", tile)
        self.dot = _load("dot.png", (TILE_SIZE // 2, TILE_SIZE // 2))
        self.power_pellet = _load("power_pellet.png", (TILE_SIZE - 6, TILE_SIZE - 6))
        self.background = _load("background.png")  # ukuran custom, di-scale ke screen saat dipakai

        loaded = [n for n, v in vars(self).items() if v is not None]
        if loaded:
            print(f"[assets] Sprite custom terdeteksi: {', '.join(loaded)}")
        else:
            print("[assets] Tidak ada sprite custom, memakai shape default.")
