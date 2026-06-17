# 单词阶梯 / Word Ladder

一个使用 Python 标准库实现的控制台单词阶梯小游戏。玩家需要把起始单词一步步变成目标单词，每一步只能修改一个字母，并且新单词必须存在于当前难度词表中。支持中英双语、难度设置、音效、音量、排行榜和自动化测试。

A pure Python standard-library console word ladder game. Transform the start word into the goal word, changing exactly one letter per step and using only words from the current difficulty word list. Includes bilingual zh/en UI, difficulty settings, terminal sound, volume control, score history, and automated tests.

## 功能 / Features

- 纯 Python 标准库，无第三方依赖 / Pure Python stdlib, no third-party dependencies
- 单词阶梯谜题 / Word ladder puzzles
- 每一步必须只改一个字母 / Each step must change exactly one letter
- 内置 easy / normal / hard 词表和谜题 / Built-in word sets and puzzles
- `hint` 显示当前单词可走的相邻单词 / `hint` shows neighboring valid words
- BFS 最短路径用于失败提示 / BFS shortest path shown after failure
- 中英双语界面，可在设置中切换 / Bilingual zh/en UI with language toggle
- JSON 持久化设置和排行榜 / JSON-persistent settings and top scores
- 终端铃声音效，音量 0-3 / Terminal bell sound with volume 0-3
- 自动化测试覆盖核心逻辑、菜单、设置、音效和分数 / Automated tests for core logic, menus, settings, sound, and scores

## 快速开始 / Quick start

```bash
cd ~/games/word-ladder
python3 game.py
```

## 操作 / Controls

主菜单 / Main menu:

| 输入 / Input | 作用 / Action |
|---|---|
| `p` | 开始游戏 / play |
| `h` | 查看帮助 / help |
| `s` | 设置语言、音效、音量、难度 / settings |
| `c` | 查看排行榜 / scores |
| `q` | 退出 / quit |

游戏中 / During a puzzle:

| 输入 / Input | 作用 / Action |
|---|---|
| 单词 / word | 提交下一步单词 / submit next word |
| `hint` | 查看可选相邻词 / show neighboring valid words |
| `q` | 放弃本局 / quit round |

## 难度与计分 / Difficulty and scoring

| 难度 / Difficulty | 最大步数 / Moves | 分数倍率 / Bonus |
|---|---:|---:|
| easy | 6 | 1 |
| normal | 8 | 2 |
| hard | 10 | 3 |

成功得分 / Solved score:

```text
(50 + moves_left * 10 + max(0, 8 - path_length) * 5) * difficulty_bonus
```

放弃或步数耗尽不得分。
Quitting or running out of moves gives no score.

## 测试 / Tests

```bash
cd ~/games/word-ladder
python3 -m py_compile game.py word_ladder.py i18n.py settings.py score.py sound.py
python3 tests/run_tests.py
```

当前测试数量 / Current test count: 49.

## 文件结构 / Project layout

```text
word-ladder/
├── game.py          # 主菜单与交互流程 / menus and gameplay
├── word_ladder.py   # 核心阶梯与路径逻辑 / core ladder and path logic
├── i18n.py          # 中英文本 / bilingual strings
├── settings.py      # 设置保存 / settings persistence
├── score.py         # 排行榜 / scoreboard
├── sound.py         # 终端音效 / terminal sound
└── tests/
    ├── test_core.py
    ├── test_game.py
    ├── test_modules.py
    └── run_tests.py
```
