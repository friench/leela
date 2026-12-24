#!/usr/bin/env python3
"""Собирает universal/ из skills/leela/ и tools/template.md.

    python3 tools/build.py          # пересобрать
    python3 tools/build.py --check  # только проверить: код 1, если собранное устарело

Файлы в universal/ руками не правьте: меняйте исходник и пересобирайте.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "leela"
SOURCES = {
    "SKILL.md": SKILL / "SKILL.md",
    "rules.md": SKILL / "references" / "rules.md",
    "board.md": SKILL / "references" / "board.md",
}
OUTPUTS = {"полный": "leela.md", "короткий": "leela-short.md"}

# Самый тесный подтверждённый лимит поля инструкции: проекты Perplexity.
SHORT_LIMIT = 8000

# В SKILL.md написано про скрипт и отдельные файлы, в универсальном тексте их нет.
# Каждая строка должна встретиться ровно один раз, иначе сборка остановится.
REPLACE = [
    ("(см. rules.md)", "(см. правила)"),
    ("бросок скриптом → перемещение по board.md", "бросок → перемещение по доске"),
    ("интеграция по rules.md", "интеграция по правилам"),
    ("(и в файле сессии)", "(и в записи партии)"),
]


def read(name: str) -> str:
    text = SOURCES[name].read_text(encoding="utf-8")
    if name == "SKILL.md":
        text = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)
        for old, new in REPLACE:
            if text.count(old) != 1:
                sys.exit(f"SKILL.md: «{old}» встречается {text.count(old)} раз, нужно 1. "
                         "Обновите REPLACE в tools/build.py.")
            text = text.replace(old, new)
    return text.strip()


def include(match: re.Match) -> str:
    """{{файл}} — файл целиком (SKILL.md — до первого раздела), {{файл: Раздел}} — раздел без заголовка."""
    name, title = match["file"], match["title"]
    text = read(name)
    if title is None:
        return text.split("\n## ")[0].strip() if name == "SKILL.md" else text
    sections = dict(part.split("\n", 1) for part in text.split("\n## ")[1:])
    if title not in sections:
        sys.exit(f"{name}: нет раздела «{title}». Обновите tools/template.md.")
    return sections[title].strip()


def build(variant: str) -> str:
    text = (ROOT / "tools" / "template.md").read_text(encoding="utf-8")
    for other in OUTPUTS:
        keep = r"\1" if other == variant else ""
        text = re.sub(rf"<!-- {other} -->\n(.*?)<!-- /{other} -->\n", keep, text, flags=re.S)
    text = re.sub(r"\{\{(?P<file>[\w.]+)(?:: (?P<title>[^}]+))?\}\}", include, text)
    return re.sub(r"\n{3,}", "\n\n", text).strip() + "\n"


def main() -> None:
    check = "--check" in sys.argv[1:]
    stale = False
    for variant, filename in OUTPUTS.items():
        text = build(variant)
        if variant == "короткий" and len(text) > SHORT_LIMIT:
            sys.exit(f"{filename}: {len(text)} знаков, лимит {SHORT_LIMIT}.")
        path = ROOT / "universal" / filename
        if check:
            same = path.exists() and path.read_text(encoding="utf-8") == text
            stale = stale or not same
            print(f"universal/{filename}: {'совпадает' if same else 'РАСХОДИТСЯ с исходником'}")
        else:
            path.parent.mkdir(exist_ok=True)
            path.write_text(text, encoding="utf-8")
            print(f"universal/{filename}: {len(text)} знаков")
    if stale:
        sys.exit("Пересоберите: python3 tools/build.py")


if __name__ == "__main__":
    main()
