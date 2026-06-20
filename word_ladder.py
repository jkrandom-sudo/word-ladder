"""Core logic for Word Ladder."""
import random

WORDS = {
    "easy": {"cold", "cord", "card", "ward", "warm", "bold", "bald", "bard"},
    "normal": {"stone", "shone", "phone", "phony", "penny", "peony", "stony", "atone"},
    "hard": {"planet", "planer", "placer", "plater", "slater", "slayer", "player", "prayer"},
}
PUZZLES = {
    "easy": [("cold", "warm"), ("bold", "card")],
    "normal": [("stone", "phony"), ("atone", "penny")],
    "hard": [("planet", "player"), ("placer", "prayer")],
}
DIFFICULTY_CONFIG = {
    "easy": {"moves": 6, "bonus": 1},
    "normal": {"moves": 8, "bonus": 2},
    "hard": {"moves": 10, "bonus": 3},
}


def config(difficulty):
    return DIFFICULTY_CONFIG.get(difficulty, DIFFICULTY_CONFIG["normal"])


def word_set(difficulty):
    return set(WORDS.get(difficulty, WORDS["normal"]))


def differs_by_one(a, b):
    return len(a) == len(b) and sum(x != y for x, y in zip(a, b)) == 1


def valid_step(current, nxt, words):
    nxt = nxt.strip().lower()
    if not nxt or not nxt.isalpha():
        return False
    if len(nxt) != len(current):
        return False
    return nxt in words and differs_by_one(current, nxt)


def choose_puzzle(difficulty, rng=None):
    rng = rng or random
    return rng.choice(PUZZLES.get(difficulty, PUZZLES["normal"]))


def neighbors(word, words):
    return sorted(w for w in words if differs_by_one(word, w))


def shortest_path(start, goal, words):
    queue = [(start, [start])]
    seen = {start}
    while queue:
        word, path = queue.pop(0)
        if word == goal:
            return path
        for nxt in neighbors(word, words):
            if nxt not in seen:
                seen.add(nxt)
                queue.append((nxt, path + [nxt]))
    return None


def score_for(difficulty, moves_left, path_len, solved=True):
    if not solved:
        return 0
    return (50 + moves_left * 10 + max(0, 8 - path_len) * 5) * config(difficulty)["bonus"]
