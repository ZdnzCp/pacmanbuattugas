# Folder Assets

Taruh gambar (format PNG, disarankan background transparan) di folder ini
dengan nama file TEPAT seperti di bawah. Semuanya opsional — kalau tidak ada,
game otomatis pakai shape sederhana (lingkaran/kotak warna) sebagai pengganti.

| Nama File yang Dibutuhkan | Dipakai untuk |
|---|---|
| `player.png` | Sprite Pac-Man |
| `ghost_red.png` | Sprite ghost 1 (mode SCATTER/CHASE) |
| `ghost_pink.png` | Sprite ghost 2 (mode SCATTER/CHASE) |
| `ghost_frightened.png` | Sprite semua ghost saat state FRIGHTENED |
| `wall.png` | Tekstur dinding (di-tile berulang per kotak) |
| `dot.png` | Sprite dot kecil (makanan biasa) |
| `power_pellet.png` | Sprite power pellet (dot besar) |
| `background.png` | Background di belakang maze (opsional, ukuran bebas — otomatis di-scale) |

## Tips Ukuran Gambar

- `player.png`, `ghost_*.png`, `wall.png`: idealnya persegi (misal 32x32 atau 64x64 px),
  akan otomatis di-scale ke ukuran 1 kotak grid (28x28 px) oleh kode.
- `dot.png`: gambar kecil, akan di-scale ke ~14x14 px.
- `power_pellet.png`: akan di-scale ke ~22x22 px.
- Gunakan PNG dengan background transparan supaya terlihat rapi di atas maze.

## Cara Cek Sprite Sudah Terbaca

Jalankan game lewat terminal (`python main.py`). Saat game start akan muncul
pesan di terminal, contoh:

```
[assets] Sprite custom terdeteksi: player, ghost_red, wall
```

Kalau nama file salah ketik / salah folder, sprite itu tidak akan muncul di
pesan tersebut dan game otomatis fallback ke shape default (tidak error).
