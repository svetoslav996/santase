# -*- coding: utf-8 -*-
"""
ОРИГИНАЛНАТА игра Сантасе - в Python прозорец, НЕ в браузър.
Файлове в една папка:
  - santase_original.py  (този файл)
  - index.html           (оригиналният HTML, който ми прати)

Инсталация (веднъж):
  pip install pywebview

Стартиране:
  В PyCharm -> Run, или: python santase_original.py
"""
import os, sys
try:
    import webview
except ImportError:
    print("Липсва pywebview. Инсталирай с: pip install pywebview")
    raise

base = os.path.dirname(os.path.abspath(__file__))
html_path = os.path.join(base, "index.html")
if not os.path.exists(html_path):
    print("Липсва index.html до този .py файл! Сложи ги в една папка.")
    sys.exit(1)

# Отваря оригиналния HTML в собствен Python прозорец
webview.create_window("Сантасе - Оригинална игра", url="file://" + html_path, width=1000, height=760)
webview.start()
