#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# link_checker.py
# Проверяет ссылки в текстовом файле.

import requests
import argparse
import re

def extract_links(text):
    """Извлекает все URL из текста."""
    return re.findall(r'https?://[^\s<>"\']+', text)

def check_link(url):
    """Проверяет, доступен ли URL."""
    try:
        response = requests.get(url, timeout=5)
        return response.status_code == 200
    except requests.RequestException:
        return False

def main():
    parser = argparse.ArgumentParser(description="проверка ссылок в файле")
    parser.add_argument("file", help="путь к текстовому файлу")
    args = parser.parse_args()

    try:
        with open(args.file, "r", encoding="utf-8") as f:
            text = f.read()
    except Exception as e:
        print(f"Ошибка чтения файла: {e}")
        return

    links = extract_links(text)
    if not links:
        print("Ссылок не найдено.")
        return

    print(f"Найдено ссылок: {len(links)}")
    for link in links:
        status = "✓" if check_link(link) else "✗"
        print(f"{status} {link}")

if __name__ == "__main__":
    main()
