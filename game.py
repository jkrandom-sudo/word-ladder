"""Console Word Ladder game."""
import random
import sys

import i18n
import score as score_mod
import settings as settings_mod
import word_ladder as core
from sound import Sound


class QuitGame(Exception):
    pass


def _print(out, text=""):
    print(text, file=out)


def show_header(settings, out):
    lang = settings["lang"]
    _print(out, i18n.t(lang, "header_line"))
    _print(out, i18n.t(lang, "title"))
    _print(out, i18n.t(lang, "header_line"))


def show_help(settings, input_func=input, out=sys.stdout):
    lang = settings["lang"]
    show_header(settings, out)
    _print(out, i18n.t(lang, "help_title"))
    _print(out, i18n.t(lang, "help_text"))
    input_func(i18n.t(lang, "press_enter"))


def show_scores(settings, input_func=input, out=sys.stdout):
    lang = settings["lang"]
    show_header(settings, out)
    _print(out, i18n.t(lang, "scores"))
    scores = score_mod.load()
    if not scores:
        _print(out, i18n.t(lang, "no_scores"))
    for idx, item in enumerate(scores, 1):
        _print(out, i18n.t(lang, "score_entry", idx=idx, name=item['name'],
                       score=item['score'], difficulty=item['difficulty']))
    input_func(i18n.t(lang, "press_enter"))


def settings_menu(settings, input_func=input, out=sys.stdout):
    while True:
        lang = settings["lang"]
        show_header(settings, out)
        _print(out, i18n.t(lang, "settings"))
        _print(out, f"{i18n.t(lang, 'lang')}: {settings['lang']}")
        _print(out, f"{i18n.t(lang, 'sound')}: {i18n.t(lang, 'on' if settings['sound'] else 'off')}")
        _print(out, f"{i18n.t(lang, 'volume')}: {settings['volume']}")
        _print(out, f"{i18n.t(lang, 'difficulty')}: {settings['difficulty']}")
        _print(out, i18n.t(lang, "settings_menu"))
        choice = input_func(i18n.t(lang, "choice")).strip().lower()
        if choice == "1":
            settings_mod.cycle_lang(settings)
        elif choice == "2":
            settings_mod.toggle_sound(settings)
        elif choice == "3":
            settings_mod.cycle_volume(settings)
        elif choice == "4":
            settings_mod.cycle_difficulty(settings)
        elif choice in ("b", "q"):
            settings_mod.save(settings)
            return
        else:
            _print(out, i18n.t(lang, "unknown"))


def play_round(settings, sound, input_func=input, out=sys.stdout, rng=None):
    rng = rng or random.Random()
    lang = settings["lang"]
    difficulty = settings["difficulty"]
    start, goal = core.choose_puzzle(difficulty, rng)
    words = core.word_set(difficulty)
    moves_left = core.config(difficulty)["moves"]
    current = start
    path = [start]
    _print(out, i18n.t(lang, "puzzle", start=start, goal=goal))
    while moves_left > 0:
        _print(out, i18n.t(lang, "status", current=current,
                           moves=moves_left,
                           path=i18n.t(lang, "path_separator").join(path)))
        try:
            raw = input_func(i18n.t(lang, "word_prompt"))
        except EOFError as exc:
            raise QuitGame() from exc
        choice = raw.strip().lower()
        if choice == "q":
            _print(out, i18n.t(lang, "quit_round"))
            return None
        if choice == "hint":
            opts = [w for w in core.neighbors(current, words) if w not in path]
            if opts:
                _print(out, i18n.t(lang, "hint", options=", ".join(opts)))
            else:
                _print(out, i18n.t(lang, "no_hint"))
            continue
        if not core.valid_step(current, choice, words):
            _print(out, i18n.t(lang, "invalid_word"))
            sound.incorrect()
            continue
        current = choice
        path.append(current)
        moves_left -= 1
        sound.correct()
        if current == goal:
            score = core.score_for(difficulty, moves_left, len(path), True)
            sound.win()
            _print(out, i18n.t(lang, "solved", score=score))
            return {"result": "win", "score": score, "path": path,
                    "moves_left": moves_left, "difficulty": difficulty}
    sound.lose()
    shortest = core.shortest_path(start, goal, words)
    _print(out, i18n.t(lang, "failed",
                           path=i18n.t(lang, "path_separator").join(shortest or [])))
    return {"result": "loss", "score": 0, "path": path,
            "moves_left": 0, "difficulty": difficulty}


def main_menu(input_func=input, out=sys.stdout):
    settings = settings_mod.load()
    while True:
        lang = settings["lang"]
        sound = Sound(settings["sound"], settings["volume"], out)
        show_header(settings, out)
        _print(out, i18n.t(lang, "main_menu"))
        try:
            choice = input_func(i18n.t(lang, "choice")).strip().lower()
        except EOFError:
            choice = "q"
        if choice == "p":
            try:
                result = play_round(settings, sound, input_func, out)
            except QuitGame:
                _print(out, i18n.t(lang, "bye"))
                return
            if result and result["score"] > 0:
                name = input_func(i18n.t(lang, "name_prompt")).strip()
                if name:
                    score_mod.add(name, result["score"], result["difficulty"])
                    _print(out, i18n.t(lang, "saved"))
                else:
                    _print(out, i18n.t(lang, "not_saved"))
        elif choice == "h":
            show_help(settings, input_func, out)
        elif choice == "s":
            settings_menu(settings, input_func, out)
        elif choice == "c":
            show_scores(settings, input_func, out)
        elif choice == "q":
            _print(out, i18n.t(lang, "bye"))
            return
        else:
            _print(out, i18n.t(lang, "unknown"))


if __name__ == "__main__":
    main_menu()
