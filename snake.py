# -*- coding: utf-8 -*-
"""贪吃蛇游戏（Pygame 实现）

操作说明：
    方向键 / WASD ：控制移动方向
    按住 空格     ：加速（2 倍速度）
    P            ：暂停 / 继续
    R 或 空格     ：游戏结束后重新开始
    Esc           ：退出游戏

运行前请先安装 pygame：pip install pygame
"""
import random
from pathlib import Path

import pygame

# ---------- 基本配置 ----------
CELL = 32                      # 每格像素大小
GRID_W, GRID_H = 20, 20        # 网格列数、行数
HEADER = 64                    # 顶部信息栏高度
WIDTH = CELL * GRID_W
HEIGHT = HEADER + CELL * GRID_H
FPS = 60

# 颜色 (R, G, B)
COLOR_BG = (24, 28, 38)
COLOR_GRID = (32, 37, 52)
COLOR_HEADER = (18, 21, 30)
COLOR_HEAD = (110, 220, 145)
COLOR_BODY = (74, 190, 110)
COLOR_FOOD = (235, 85, 85)
COLOR_TEXT = (230, 232, 240)
COLOR_MUTED = (130, 136, 155)
COLOR_SPEED = (240, 190, 80)

BASE_SPEED = 150        # 初始每步间隔（毫秒），越小越快
MIN_SPEED = 65          # 最快速度
SPEED_STEP = 3          # 每吃一个食物加快的毫秒数

# 按键 -> 方向 (dx, dy)
DIRECTIONS = {
    pygame.K_UP: (0, -1), pygame.K_w: (0, -1),
    pygame.K_DOWN: (0, 1), pygame.K_s: (0, 1),
    pygame.K_LEFT: (-1, 0), pygame.K_a: (-1, 0),
    pygame.K_RIGHT: (1, 0), pygame.K_d: (1, 0),
}

HIGHSCORE_FILE = Path(__file__).with_name("highscore.txt")


def load_chinese_font(size):
    """加载支持中文的字体，找不到则退回 pygame 默认字体。"""
    for name in ("microsoftyahei", "msyh", "simhei", "dengxian", "simsun"):
        path = pygame.font.match_font(name)
        if path:
            return pygame.font.Font(path, size)
    return pygame.font.Font(None, size)


def shade(color, factor):
    """按比例调暗颜色。"""
    return tuple(max(0, min(255, int(c * factor))) for c in color)


class SnakeGame:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("贪吃蛇")
        self.clock = pygame.time.Clock()
        self.font_big = load_chinese_font(44)
        self.font_mid = load_chinese_font(24)
        self.highscore = self._load_highscore()
        self.reset()

    # ---------- 最高分存档 ----------
    @staticmethod
    def _load_highscore():
        try:
            return int(HIGHSCORE_FILE.read_text(encoding="utf-8").strip())
        except (OSError, ValueError):
            return 0

    def _save_highscore(self):
        try:
            HIGHSCORE_FILE.write_text(str(self.highscore), encoding="utf-8")
        except OSError:
            pass

    # ---------- 游戏状态 ----------
    def reset(self):
        """重新开始一局。"""
        cx, cy = GRID_W // 2, GRID_H // 2
        self.snake = [(cx, cy), (cx - 1, cy), (cx - 2, cy)]   # 蛇身，[0] 为蛇头
        self.direction = (1, 0)
        self.pending = []       # 待执行的方向队列，防止快速连按导致蛇掉头
        self.food = None
        self.score = 0
        self.grow = 0           # 待增长格数
        self.move_interval = BASE_SPEED
        self.acc = 0            # 移动计时器
        self.running = True
        self.paused = False
        self.speeding = False   # 是否按住空格加速
        self.game_over = False
        self.won = False
        self._spawn_food()

    def _spawn_food(self):
        """在蛇身之外的空白格随机生成食物。"""
        free = [(x, y) for x in range(GRID_W) for y in range(GRID_H)
                if (x, y) not in self.snake]
        if not free:            # 蛇填满整个棋盘，通关
            self.food = None
            self.won = True
            self.game_over = True
            return
        self.food = random.choice(free)

    # ---------- 输入 ----------
    def _handle_key(self, key):
        if key == pygame.K_ESCAPE:
            self.running = False
        elif self.game_over:
            if key in (pygame.K_r, pygame.K_SPACE):
                self.reset()
        elif key == pygame.K_SPACE:
            self.speeding = True
        elif key == pygame.K_p:
            self.paused = not self.paused
        elif key in DIRECTIONS and not self.paused:
            new_dir = DIRECTIONS[key]
            last = self.pending[-1] if self.pending else self.direction
            # 不能与当前方向相同，也不能反向（180 度掉头）
            if new_dir != last and new_dir != (-last[0], -last[1]):
                self.pending.append(new_dir)

    # ---------- 游戏逻辑 ----------
    def _move(self):
        """蛇前进一步，处理吃食物与碰撞。"""
        if self.pending:
            self.direction = self.pending.pop(0)
        dx, dy = self.direction
        hx, hy = self.snake[0]
        new_head = (hx + dx, hy + dy)

        # 穿墙：从一侧边界出去，就从另一侧边界进来
        new_head = (new_head[0] % GRID_W, new_head[1] % GRID_H)

        # 尾部即将挪走时不算撞到自己；吃食物后尾部不动，则整条蛇都要检查
        body = self.snake if self.grow else self.snake[:-1]
        if new_head in body:
            self.game_over = True
            if self.score > self.highscore:
                self.highscore = self.score
                self._save_highscore()
            return

        self.snake.insert(0, new_head)

        if new_head == self.food:
            self.score += 10
            self.grow += 1
            self.move_interval = max(MIN_SPEED, self.move_interval - SPEED_STEP)
            self._spawn_food()

        if self.grow:
            self.grow -= 1
        else:
            self.snake.pop()

    # ---------- 绘制 ----------
    def _draw_cell(self, x, y, color, radius):
        rect = pygame.Rect(x * CELL + 2, HEADER + y * CELL + 2,
                           CELL - 4, CELL - 4)
        pygame.draw.rect(self.screen, color, rect, border_radius=radius)

    def _draw_head_eyes(self):
        hx, hy = self.snake[0]
        dx, dy = self.direction
        cx = hx * CELL + CELL // 2
        cy = HEADER + hy * CELL + CELL // 2
        px, py = -dy, dx            # 垂直于前进方向的向量
        for s in (7, -7):           # 两只眼睛对称分布
            ex = cx + dx * 5 + px * s
            ey = cy + dy * 5 + py * s
            pygame.draw.circle(self.screen, (255, 255, 255), (ex, ey), 5)
            pygame.draw.circle(self.screen, (30, 34, 46),
                               (ex + dx * 2, ey + dy * 2), 2)

    def _draw_overlay(self, title, subtitle):
        """半透明遮罩 + 居中文字。"""
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 150))
        self.screen.blit(overlay, (0, 0))
        t1 = self.font_big.render(title, True, COLOR_TEXT)
        t2 = self.font_mid.render(subtitle, True, COLOR_MUTED)
        self.screen.blit(t1, (WIDTH // 2 - t1.get_width() // 2, HEIGHT // 2 - 60))
        self.screen.blit(t2, (WIDTH // 2 - t2.get_width() // 2, HEIGHT // 2 + 10))

    def _draw(self):
        self.screen.fill(COLOR_BG)

        # 顶部信息栏
        pygame.draw.rect(self.screen, COLOR_HEADER, (0, 0, WIDTH, HEADER))
        score_text = self.font_mid.render(f"分数：{self.score}", True, COLOR_TEXT)
        high_text = self.font_mid.render(f"最高分：{self.highscore}", True, COLOR_MUTED)
        self.screen.blit(score_text, (20, (HEADER - score_text.get_height()) // 2))
        self.screen.blit(high_text, (WIDTH - high_text.get_width() - 20,
                                     (HEADER - high_text.get_height()) // 2))
        if self.speeding:
            speed_text = self.font_mid.render("加速中 ×2", True, COLOR_SPEED)
            self.screen.blit(speed_text, (WIDTH // 2 - speed_text.get_width() // 2,
                                          (HEADER - speed_text.get_height()) // 2))

        # 棋盘网格线
        for x in range(GRID_W):
            for y in range(GRID_H):
                pygame.draw.rect(self.screen, COLOR_GRID,
                                 (x * CELL, HEADER + y * CELL, CELL, CELL), 1)

        # 食物（带轻微呼吸动画）
        if self.food:
            pulse = (pygame.time.get_ticks() // 300) % 2
            r = CELL // 2 - 5 - pulse * 2
            fx = self.food[0] * CELL + CELL // 2
            fy = HEADER + self.food[1] * CELL + CELL // 2
            pygame.draw.circle(self.screen, COLOR_FOOD, (fx, fy), r)

        # 蛇身：蛇头最亮，越靠近尾巴越暗
        for i, (sx, sy) in enumerate(self.snake):
            if i == 0:
                self._draw_cell(sx, sy, COLOR_HEAD, radius=10)
            else:
                factor = 1 - 0.35 * (i / len(self.snake))
                self._draw_cell(sx, sy, shade(COLOR_BODY, factor), radius=7)
        self._draw_head_eyes()

        # 暂停 / 结束提示
        if self.paused:
            self._draw_overlay("已暂停", "按 P 继续")
        elif self.game_over:
            if self.won:
                self._draw_overlay("你赢了！", "按 R 再来一局")
            else:
                self._draw_overlay("游戏结束", f"最终得分：{self.score}    按 R 或空格 重新开始")

        pygame.display.flip()

    # ---------- 主循环 ----------
    def run(self):
        while self.running:
            dt = self.clock.tick(FPS)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                elif event.type == pygame.KEYDOWN:
                    self._handle_key(event.key)
                elif event.type == pygame.KEYUP and event.key == pygame.K_SPACE:
                    self.speeding = False

            # 蛇按固定时间间隔移动，保证速度稳定
            if not self.paused and not self.game_over:
                # 按住空格时速度提升 2 倍（移动间隔减半）
                interval = self.move_interval // 2 if self.speeding else self.move_interval
                self.acc += dt
                while self.acc >= interval:
                    self._move()
                    self.acc -= interval
                    if self.game_over:
                        self.acc = 0
                        break

            self._draw()

        pygame.quit()


if __name__ == "__main__":
    SnakeGame().run()
