"""Bilingual strings."""

LANG_ALIASES = {
    "zh_CN": "zh", "zh_TW": "zh", "zh_HK": "zh",
    "en_US": "en", "en_GB": "en", "en_AU": "en",
}

STRINGS = {
    "en": {
        "title": "Word Ladder",
        "main_menu": "[P]lay  [H]elp  [S]ettings  S[c]ores  [Q]uit",
        "choice": "Choice: ",
        "bye": "Bye!",
        "unknown": "Unknown choice.",
        "help_title": "Help",
        "help_text": "Transform the start word into the goal word. Each step must change exactly one letter and be in the word list. Use hint or q.",
        "press_enter": "Press Enter to continue...",
        "settings": "Settings",
        "settings_menu": "1.Language  2.Sound  3.Volume  4.Difficulty  [B]ack",
        "lang": "Language",
        "sound": "Sound",
        "volume": "Volume",
        "difficulty": "Difficulty",
        "on": "on",
        "off": "off",
        "scores": "Scores",
        "no_scores": "No scores yet.",
        "name_prompt": "Name for score: ",
        "saved": "Score saved.",
        "not_saved": "Score not saved.",
        "puzzle": "Start: {start} -> Goal: {goal}",
        "status": "Current: {current} | Moves left: {moves} | Path: {path}",
        "word_prompt": "Next word (hint/q): ",
        "invalid_word": "Invalid step. Change one letter and use a listed word.",
        "hint": "Hint options: {options}",
        "no_hint": "No neighboring words available.",
        "solved": "Solved! Score {score}",
        "failed": "Out of moves. Shortest path: {path}",
        "quit_round": "Round abandoned.",
        "header_line": "=" * 24,
        "path_separator": " -> ",
        "score_entry": "{idx}. {name} - {score} ({difficulty})",
    },
    "zh": {
        "title": "单词阶梯",
        "main_menu": "[P]开始  [H]帮助  [S]设置  [C]排行  [Q]退出",
        "choice": "选择：",
        "bye": "再见！",
        "unknown": "未知选择。",
        "help_title": "帮助",
        "help_text": "把起始单词一步步变成目标单词。每步只能改一个字母，且必须在词表中。可输入 hint 或 q。",
        "press_enter": "按回车继续...",
        "settings": "设置",
        "settings_menu": "1.语言  2.音效  3.音量  4.难度  [B]返回",
        "lang": "语言",
        "sound": "音效",
        "volume": "音量",
        "difficulty": "难度",
        "on": "开",
        "off": "关",
        "scores": "排行榜",
        "no_scores": "暂无分数。",
        "name_prompt": "输入名字保存分数：",
        "saved": "分数已保存。",
        "not_saved": "未保存分数。",
        "puzzle": "起点：{start} -> 目标：{goal}",
        "status": "当前：{current} | 剩余步数：{moves} | 路径：{path}",
        "word_prompt": "下一个单词（hint/q）：",
        "invalid_word": "无效步骤。只能改一个字母，并且必须在词表中。",
        "hint": "提示选项：{options}",
        "no_hint": "没有可用相邻单词。",
        "solved": "已解决！分数 {score}",
        "failed": "步数耗尽。最短路径：{path}",
        "quit_round": "已放弃本局。",
        "header_line": "=" * 24,
        "path_separator": " -> ",
        "score_entry": "{idx}. {name} - {score} ({difficulty})",
    },
}


def t(lang, key, **kwargs):
    resolved = LANG_ALIASES.get(lang, lang)
    text = STRINGS.get(resolved, STRINGS["en"]).get(key, key)
    try:
        return text.format(**kwargs)
    except Exception:
        return text
