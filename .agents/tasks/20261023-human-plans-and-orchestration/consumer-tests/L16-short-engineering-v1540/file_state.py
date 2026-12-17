#!/usr/bin/env python3
"""Показывает, существует ли файл и есть ли в нём байты."""

import argparse
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description="Определить состояние файла по размеру.")
    parser.add_argument("path", help="путь к файлу")
    args = parser.parse_args()

    try:
        size = Path(args.path).stat().st_size
    except FileNotFoundError:
        print("отсутствует")
    else:
        print("пустой" if size == 0 else "непустой")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
