# 🐍 贪吃蛇 Snake Game

一个使用 **Python** 和 **Pygame** 开发的经典贪吃蛇游戏，包含完整的游戏逻辑、动画细节和最高分存档。

A classic Snake game built with **Python** and **Pygame**, featuring complete game logic, polished animations and a persistent high score.

![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)
![Pygame](https://img.shields.io/badge/Pygame-2.6-FFD43B)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey)
![AI-Assisted](https://img.shields.io/badge/AI--Assisted-Claude%20Code-CC5C2C)

---

## 📖 项目简介 About

这是我学习编程时完成的个人项目：用 Python 的 Pygame 库从零开发了一个贪吃蛇游戏。游戏支持方向键和 WASD 操作、空格加速、暂停、穿墙移动；每吃一个食物速度会加快，最高分会自动保存到本地文件。

This is a personal project from my programming journey: a Snake game built from scratch with Python and Pygame. It supports arrow-key and WASD controls, a speed boost, pause, and wrap-around walls. Eating food speeds the snake up, and the high score is saved to a local file.

整个项目在 AI 编程助手（Claude Code）的辅助下完成——**我负责设计功能、试玩验证、理解每一行代码，AI 负责生成代码**。

The project was developed with the help of an AI coding assistant (Claude Code) — **I was responsible for designing the features, testing the game and understanding every line of code, while the AI handled code generation.**

## 🖼️ 游戏截图 Screenshots

![游戏进行中](screenshot.png)

*游戏进行中 / Gameplay*

![游戏结束](screenshot_gameover.png)

*游戏结束画面 / Game over screen*

## ✨ 功能特性 Features

- 🎮 方向键 / WASD 双重操作 — Arrow keys / WASD controls
- ⚡ 按住空格 2 倍加速 — Hold Space for a 2× speed boost
- ⏸️ P 键暂停 / 继续 — P to pause / resume
- 🌐 穿墙移动（从一侧出去，从另一侧进来）— Wrap-around walls
- 🍎 每吃一个食物，速度加快一点 — Speed increases with every food eaten
- 🏆 最高分本地存档，下次打开还在 — High score saved locally, kept between sessions
- 🐍 动画细节：蛇身渐变、蛇头眼睛、食物呼吸动画 — Visual details: gradient body, eyes on the head, breathing-food animation
- 🏁 蛇填满整个棋盘即可通关 — Win condition: fill the entire board

## 🎮 操作说明 Controls

| 按键 Key | 功能 Action |
| :--- | :--- |
| ⬆️ ⬇️ ⬅️ ➡️ / W A S D | 控制方向 Move |
| 空格 Space（按住 Hold） | 2 倍加速 Speed boost |
| P | 暂停 / 继续 Pause / Resume |
| R 或 空格 R or Space | 游戏结束后重新开始 Restart after game over |
| Esc | 退出游戏 Quit |

## 🚀 快速开始 Quick Start

### 第 1 步：安装 Python / Step 1: Install Python

到 [python.org](https://www.python.org/downloads/) 下载并安装 Python **3.11 或更高版本**。Windows 安装时请务必勾选 **"Add Python to PATH"**。

Download and install Python **3.11+** from [python.org](https://www.python.org/downloads/). On Windows, make sure to check **"Add Python to PATH"** during installation.

### 第 2 步：安装 Pygame / Step 2: Install Pygame

在终端（命令提示符）里运行：

Run this command in your terminal:

```bash
pip install pygame
```

### 第 3 步：运行游戏 / Step 3: Run the Game

```bash
python snake.py
```

> 💡 游戏运行时会在同目录下自动生成 `highscore.txt`，用来保存最高分。
>
> 💡 A `highscore.txt` file is created automatically next to the game to store the high score.

## 🛠️ 技术栈 Tech Stack

| 技术 Technology | 用途 Used for |
| :--- | :--- |
| Python | 编程语言 Programming language |
| Pygame | 游戏开发库：窗口、画面、键盘输入 Game library: window, graphics, keyboard input |
| Git & GitHub | 版本管理与代码托管 Version control and code hosting |

## 📁 项目结构 Project Structure

```
snake贪吃蛇/
├── snake.py                # 游戏全部代码（约 280 行）All game code (~280 lines)
├── screenshot.png          # 游戏截图（README 用）Screenshot for README
├── screenshot_gameover.png # 游戏结束截图（README 用）Game-over screenshot for README
└── highscore.txt           # 最高分存档，运行游戏后自动生成 Auto-generated high-score file
```

## 🤖 开发方式 How It Was Built

这个项目是我在学习 **AI 辅助编程（Vibe Coding）** 过程中完成的，开发工具是 Claude Code。

This project was completed while learning **AI-assisted development (Vibe Coding)**, using Claude Code as the tool.

**我负责的部分 / My part：**

- 设计玩法细节：穿墙、加速、暂停、最高分存档等功能需求
- 试玩验证：找出 bug 并向 AI 描述问题
- 学习理解：读懂并能够解释全部代码

- Deciding the gameplay details: wrap-around walls, speed boost, pause, high-score saving
- Playtesting: finding bugs and describing them to the AI
- Learning: reading and understanding the full codebase

**AI 负责的部分 / The AI's part：**

- 根据我的需求生成代码、解释技术概念、修复问题

- Generating code from my requirements, explaining concepts, and fixing issues

> ✅ 我能理解并解释项目里的每一行代码，可以随时在原有功能基础上继续修改和扩展。
>
> ✅ I understand and can explain every line of code in this project, and can keep modifying and extending it.

## 📚 我学到了什么 What I Learned

- Python 基础：变量、列表、字典、函数、类（面向对象编程）
- 游戏主循环的原理：处理输入 → 更新逻辑 → 绘制画面，每秒循环 60 次
- 用固定时间间隔控制蛇的速度，让速度稳定不随电脑性能变化
- 用队列解决「快速连按导致蛇 180 度掉头」的细节问题
- 文件读写（最高分存档）与异常处理（存档文件损坏时不崩溃）
- 使用 Git 管理代码版本，用 GitHub 托管项目
- 与 AI 协作的方法：如何清晰描述需求、如何验证 AI 生成的代码

- Python fundamentals: variables, lists, dictionaries, functions, classes (object-oriented programming)
- How a game loop works: handle input → update logic → draw, 60 times per second
- Controlling game speed with fixed time intervals, independent of computer performance
- Using a queue to prevent the snake from instantly reversing into itself on rapid key presses
- File I/O (high-score saving) and error handling (the game doesn't crash if the save file is corrupted)
- Managing code versions with Git and hosting projects on GitHub
- Collaborating with AI: describing requirements clearly and verifying AI-generated code

## 🔮 后续计划 Roadmap

- [ ] 音效与背景音乐 — Sound effects and background music
- [ ] 障碍物模式 — Obstacle mode
- [ ] 难度选择 — Difficulty levels

---

*本项目为个人学习项目，供学习交流使用。This project is for personal learning purposes.*
