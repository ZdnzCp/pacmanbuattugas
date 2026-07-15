# Pac-Man Sederhana — Ghost AI (FSM + A* Pathfinding)

Game sederhana bergenre Pac-Man dengan **2 NPC (ghost)** yang mengambil
keputusan secara otomatis menggunakan **dua teknik AI**:

1. **Finite State Machine (FSM)** — mengatur "mode" perilaku ghost:
   - `SCATTER` — ghost menuju sudut maze miliknya sendiri (menghindar dari player)
   - `CHASE` — ghost mengejar posisi player
   - `FRIGHTENED` — dipicu saat player memakan power pellet; ghost lari menjauhi player
   - Transisi `SCATTER` ⇄ `CHASE` diatur berbasis **timer** (lihat `SCATTER_DURATION`
     dan `CHASE_DURATION` di `constants.py`), meniru mekanisme ghost pada Pac-Man asli.

2. **A\* Pathfinding** — saat state `SCATTER` maupun `CHASE`, ghost menghitung
   jalur nyata di dalam maze (bukan sekadar gerak lurus ke arah target) menuju
   titik tujuannya, sehingga ghost tidak menabrak dinding dan benar-benar
   "mencari jalan" (implementasi ada di `pathfinding.py`).

## Struktur File

| File | Isi |
|---|---|
| `main.py` | Loop game utama, rendering, input, aturan menang/kalah |
| `entities.py` | Class `Player` dan `Ghost` (termasuk logika FSM ghost) |
| `pathfinding.py` | Implementasi algoritma A* |
| `constants.py` | Konfigurasi: ukuran, warna, layout maze, durasi FSM |
| `assets.py` | Loader sprite/gambar custom (dengan fallback ke shape) |
| `assets/` | Folder tempat menaruh gambar sendiri (lihat `assets/README.md`) |

## Pakai Gambar/Sprite Sendiri

Game ini mendukung sprite custom. Taruh file PNG di folder `assets/` dengan
nama file yang sesuai (`player.png`, `ghost_red.png`, `ghost_pink.png`,
`ghost_frightened.png`, `wall.png`, `dot.png`, `power_pellet.png`,
`background.png`). Kalau file tidak ada, game otomatis pakai shape default
— jadi tidak akan error meski asset belum lengkap. Detail lengkap ada di
`assets/README.md`.

## Cara Menjalankan

```bash
pip install pygame
python main.py
```

## Kontrol

- **Arrow Key** — gerak Pac-Man (atas/bawah/kiri/kanan)
- **R** — restart game (setelah menang / game over)

## Aturan Main

- Makan semua dot kecil untuk menang.
- Dot besar (power pellet) di sudut kiri-bawah & kanan-bawah maze membuat
  semua ghost masuk state `FRIGHTENED` selama beberapa detik — saat ini,
  ghost boleh disentuh dan akan "dimakan" (reset ke posisi awal, +200 skor).
- Ghost dalam kondisi normal (`SCATTER`/`CHASE`) akan mengakhiri game
  (`GAME OVER`) jika menyentuh player.
- Label kecil di atas tiap ghost menampilkan state FSM-nya saat ini
  (`SCATTER` / `CHASE` / `FRIGHTENED`) — berguna untuk demo/penjelasan ke dosen.

## Penjelasan Singkat untuk Laporan/Presentasi

- **Kenapa FSM?** Perilaku ghost jelas terbagi menjadi beberapa mode yang
  saling eksklusif (tidak mungkin CHASE dan SCATTER bersamaan), dan transisi
  antar mode dipicu oleh kondisi/timer yang jelas — ini adalah kasus penggunaan
  klasik FSM.
- **Kenapa A\*?** Karena maze memiliki dinding, ghost tidak bisa asal jalan
  lurus ke arah player/target (bisa nabrak tembok). A* memastikan ghost
  mengambil jalur terpendek yang valid di dalam grid maze.
- **Bagaimana keduanya digabung?** FSM menentukan **target** mana yang harus
  dituju ghost (posisi player saat CHASE, sudut maze saat SCATTER), lalu A*
  menghitung **cara mencapai target itu** melalui maze.
