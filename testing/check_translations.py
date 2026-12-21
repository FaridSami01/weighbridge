"""Fail if a translation key is missing in one language, or a page uses a key
that doesn't exist. Run from the repo root:  python testing/check_translations.py"""
import glob
import re
import sys

sys.path.insert(0, '.')
from translations import TRANSLATIONS  # noqa: E402

en, ar = set(TRANSLATIONS['en']), set(TRANSLATIONS['ar'])
problems = [f'only in English: {k}' for k in sorted(en - ar)] + [f'only in Arabic: {k}' for k in sorted(ar - en)]

used = {}
for path in glob.glob('templates/*.html'):
    text = open(path, encoding='utf-8').read()
    for key in re.findall(r'\b[tT]\.([a-z_0-9]+)\b', text):   # {{ t.key }} and JS T.key
        used.setdefault(key, set()).add(path)
for key in re.findall(r"""\b_\(\s*['"]([a-z_0-9]+)['"]\s*\)""", open('app.py', encoding='utf-8').read()):
    used.setdefault(key, set()).add('app.py')
problems += [f'missing key {k!r} used in {", ".join(sorted(f))}' for k, f in sorted(used.items()) if k not in en and k != 'get']

print('\n'.join(problems) or f'OK: {len(en)} keys, all present in English and Arabic')
sys.exit(1 if problems else 0)
