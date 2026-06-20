"""
Maze Generator & Solver
========================
Rastgele labirentler üretir (Recursive Backtracking algoritması),
ardından A* algoritmasıyla çözer. Terminalde adım adım animasyon gösterir.

Kullanım:
    python maze.py                  # 21x21 varsayılan labirent
    python maze.py --width 31 --height 21
    python maze.py --no-animation    # Anında sonucu göster
"""

import random
import sys
import time
import argparse
import heapq


WALL = "##"
PATH = "  "
VISITED = ".."
START = "SS"
END = "EE"
SOLUTION = "++"


class Maze:
    def __init__(self, width: int, height: int):
        # Genişlik/yükseklik tek sayı olmalı (hücreler arası duvar payı için)
        self.width = width if width % 2 == 1 else width + 1
        self.height = height if height % 2 == 1 else height + 1
        self.grid = [[1 for _ in range(self.width)] for _ in range(self.height)]

    def generate(self, animate: bool = True, delay: float = 0.01):
        """Recursive Backtracking ile labirent üretir."""
        start_x, start_y = 1, 1
        self.grid[start_y][start_x] = 0
        stack = [(start_x, start_y)]

        while stack:
            x, y = stack[-1]
            neighbors = self._unvisited_neighbors(x, y)

            if neighbors:
                nx, ny, wx, wy = random.choice(neighbors)
                self.grid[wy][wx] = 0
                self.grid[ny][nx] = 0
                stack.append((nx, ny))

                if animate:
                    self._render(stack=stack)
                    time.sleep(delay)
            else:
                stack.pop()

        # Giriş ve çıkış noktalarını aç
        self.grid[1][0] = 0
        self.grid[self.height - 2][self.width - 1] = 0

    def _unvisited_neighbors(self, x, y):
        """İki hücre uzaklıktaki ziyaret edilmemiş komşuları bulur."""
        candidates = []
        directions = [(0, -2), (0, 2), (-2, 0), (2, 0)]
        random.shuffle(directions)

        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if 0 < nx < self.width - 1 and 0 < ny < self.height - 1:
                if self.grid[ny][nx] == 1:
                    wx, wy = x + dx // 2, y + dy // 2
                    candidates.append((nx, ny, wx, wy))
        return candidates

    def solve_astar(self, animate: bool = True, delay: float = 0.02):
        """A* algoritması ile başlangıçtan bitişe en kısa yolu bulur."""
        start = (0, 1)
        end = (self.width - 1, self.height - 2)

        def heuristic(a, b):
            return abs(a[0] - b[0]) + abs(a[1] - b[1])

        open_set = [(0, start)]
        came_from = {}
        g_score = {start: 0}
        visited_order = []

        while open_set:
            _, current = heapq.heappop(open_set)

            if current == end:
                path = self._reconstruct_path(came_from, current)
                if animate:
                    self._render(solution=path, visited=visited_order)
                return path

            visited_order.append(current)
            if animate:
                self._render(visited=visited_order)
                time.sleep(delay)

            for dx, dy in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                nx, ny = current[0] + dx, current[1] + dy
                if 0 <= nx < self.width and 0 <= ny < self.height:
                    if self.grid[ny][nx] == 0:
                        tentative_g = g_score[current] + 1
                        neighbor = (nx, ny)
                        if tentative_g < g_score.get(neighbor, float("inf")):
                            came_from[neighbor] = current
                            g_score[neighbor] = tentative_g
                            f_score = tentative_g + heuristic(neighbor, end)
                            heapq.heappush(open_set, (f_score, neighbor))
        return None

    def _reconstruct_path(self, came_from, current):
        path = [current]
        while current in came_from:
            current = came_from[current]
            path.append(current)
        path.reverse()
        return path

    def _render(self, stack=None, visited=None, solution=None):
        sys.stdout.write("\033[H\033[J")  # Ekranı temizle
        stack_set = set(stack) if stack else set()
        visited_set = set(visited) if visited else set()
        solution_set = set(solution) if solution else set()

        lines = []
        for y in range(self.height):
            row = []
            for x in range(self.width):
                pos = (x, y)
                if pos == (0, 1):
                    row.append(START)
                elif pos == (self.width - 1, self.height - 2):
                    row.append(END)
                elif pos in solution_set:
                    row.append(SOLUTION)
                elif self.grid[y][x] == 1:
                    row.append(WALL)
                elif pos in stack_set:
                    row.append(SOLUTION)
                elif pos in visited_set:
                    row.append(VISITED)
                else:
                    row.append(PATH)
            lines.append("".join(row))
        sys.stdout.write("\n".join(lines) + "\n")
        sys.stdout.flush()

    def print_static(self, solution=None):
        solution_set = set(solution) if solution else set()
        for y in range(self.height):
            row = []
            for x in range(self.width):
                pos = (x, y)
                if pos == (0, 1):
                    row.append(START)
                elif pos == (self.width - 1, self.height - 2):
                    row.append(END)
                elif pos in solution_set:
                    row.append(SOLUTION)
                elif self.grid[y][x] == 1:
                    row.append(WALL)
                else:
                    row.append(PATH)
            print("".join(row))


def main():
    parser = argparse.ArgumentParser(description="Rastgele labirent üretici ve çözücü")
    parser.add_argument("--width", type=int, default=31, help="Labirent genişliği")
    parser.add_argument("--height", type=int, default=21, help="Labirent yüksekliği")
    parser.add_argument("--no-animation", action="store_true", help="Animasyonsuz çalıştır")
    parser.add_argument("--seed", type=int, default=None, help="Rastgelelik için seed değeri")
    args = parser.parse_args()

    if args.seed is not None:
        random.seed(args.seed)

    maze = Maze(args.width, args.height)
    animate = not args.no_animation

    print("Labirent üretiliyor...\n" if animate else "", end="")
    maze.generate(animate=animate, delay=0.005)
    if animate:
        time.sleep(0.5)

    print("\nLabirent çözülüyor (A*)...\n" if animate else "", end="")
    solution = maze.solve_astar(animate=animate, delay=0.01)

    if not animate:
        maze.print_static(solution=solution)

    if solution:
        print(f"\nÇözüldü! Yol uzunluğu: {len(solution)} hücre")
    else:
        print("\nÇözüm bulunamadı.")


if __name__ == "__main__":
    main()
