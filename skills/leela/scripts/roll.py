#!/usr/bin/env python3
"""Честный бросок кубика d6 для игры Лила.

Использование:
    python3 roll.py              # один бросок: печатает число 1-6
    python3 roll.py --series     # серия: бросает, пока выпадают шестёрки,
                                 # печатает все броски и сумму, напр. "6 6 3 = 15"
    python3 roll.py --log FILE   # дополнительно дописать бросок в json-лог сессии

Криптографический ГСЧ (secrets) — бросок невозможно "подыграть".
Фасилитатор НИКОГДА не придумывает результат броска текстом.
"""
import secrets
import sys
import json
import datetime
import pathlib


def roll() -> int:
    return secrets.randbelow(6) + 1


def main() -> None:
    series = "--series" in sys.argv

    rolls = [roll()]
    if series:
        while rolls[-1] == 6:
            rolls.append(roll())

    if series:
        print(f"{' '.join(map(str, rolls))} = {sum(rolls)}")
    else:
        print(rolls[0])

    if "--log" in sys.argv:
        idx = sys.argv.index("--log") + 1
        if idx >= len(sys.argv):
            print("--log требует путь к файлу", file=sys.stderr)
            sys.exit(1)
        p = pathlib.Path(sys.argv[idx])
        entries = json.loads(p.read_text(encoding="utf-8")) if p.exists() else []
        entries.append({
            "ts": datetime.datetime.now().isoformat(timespec="seconds"),
            "rolls": rolls,
            "total": sum(rolls),
        })
        p.write_text(json.dumps(entries, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
