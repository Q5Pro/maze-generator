# 🌀 Maze Generator & Solver

Recursive Backtracking algoritmasıyla rastgele labirentler üretir, ardından
**A\* (A-star)** algoritmasıyla en kısa çözüm yolunu bulur. Tüm süreç
terminalde adım adım animasyonla izlenebilir.

![demo](demo.gif)

## Özellikler

- 🧩 Recursive Backtracking ile %100 çözülebilir labirent üretimi
- 🔍 A\* algoritması ile garantili en kısa yol çözümü
- 🎬 Terminal animasyonu (üretim ve çözüm canlı izlenebilir)
- ⚙️ Özelleştirilebilir boyut, hız ve seed değeri

## Kurulum

Hiçbir harici bağımlılık yoktur, sadece Python standart kütüphanesi kullanılır.

```bash
git clone <repo-url>
cd maze-generator
python3 maze.py
```

## Kullanım

```bash
# Varsayılan 31x21 labirent, animasyonlu
python3 maze.py

# Boyut belirterek
python3 maze.py --width 51 --height 31

# Animasyonsuz, anında sonuç
python3 maze.py --no-animation

# Tekrarlanabilir labirent için seed
python3 maze.py --seed 42
```

| Parametre | Açıklama | Varsayılan |
|---|---|---|
| `--width` | Labirent genişliği | 31 |
| `--height` | Labirent yüksekliği | 21 |
| `--no-animation` | Animasyonu kapatır | kapalı |
| `--seed` | Rastgelelik seed değeri | rastgele |

## Nasıl çalışır?

1. **Üretim:** Bir hücreden başlayıp, ziyaret edilmemiş komşulara rastgele
   ilerleyerek (DFS benzeri) labirent kazılır. Çıkmaza girince geri dönülür
   (backtrack). Bu, her hücrenin birbirine ulaşılabilir olduğu mükemmel bir
   labirent (perfect maze) garantiler.
2. **Çözüm:** A\* algoritması, Manhattan mesafesi sezgisel (heuristic)
   fonksiyonu kullanarak başlangıçtan bitişe en kısa yolu bulur.

## Lisans

MIT


---

> Made in [discord.gg/codeshare](https://discord.gg/codeshare) · [astra-dev.com.tr](https://astra-dev.com.tr)
