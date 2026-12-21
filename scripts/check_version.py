"""Refuse a change of the published site without a higher version.json number.

Usage : python3 scripts/check_version.py <base-commit>
Rule (same as AVEREO) : fix x.y.+1, feature x.+1.0, redesign +1.0.0.
"""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERSION_FILE = 'version.json'
# What ends up in the Drupal candidate or in its generated public pages.
SHIPPED_PREFIXES = ('drupal/', 'src/', 'config/', 'Images_Photos/', 'data/tarifs')
SHIPPED_FILES = {'package.json', 'package-lock.json', 'scripts/prepare_delivery.py',
                 'scripts/build-officiel.mjs', 'scripts/build-drupal-public-pages.mjs',
                 'scripts/inline-html.mjs', 'scripts/official-config.mjs', 'scripts/tariffs.mjs',
                 'scripts/adult-tariffs.mjs', 'scripts/calendar-embed.mjs'}


def parse(version):
    parts = version.split('.') if isinstance(version, str) else []
    if len(parts) != 3 or not all(p.isdigit() for p in parts):
        raise ValueError('Invalid version: %r' % (version,))
    return tuple(int(p) for p in parts)


def shipped(files):
    return [f for f in files if f in SHIPPED_FILES or f.startswith(SHIPPED_PREFIXES)]


def problems(files, current, previous):
    """current/previous: version strings; previous None when the base has no version.json."""
    try:
        now = parse(current)
    except ValueError as error:
        return [str(error)]
    if previous is None:
        return []
    before = parse(previous)
    if now < before:
        return ['Version lowered: %s -> %s' % (previous, current)]
    if shipped(files) and now == before:
        return ['Published site changed (%s): raise version.json above %s' % (', '.join(shipped(files)[:3]), previous)]
    return []


def main(base):
    git = lambda *args: subprocess.check_output(['git', *args], cwd=ROOT).decode()
    files = [f for f in git('diff', '--name-only', base, 'HEAD').splitlines() if f]
    current = json.loads((ROOT/VERSION_FILE).read_text(encoding='utf-8')).get('version')
    inside = git('ls-tree', '--name-only', base, VERSION_FILE).strip()
    previous = json.loads(git('show', '%s:%s' % (base, VERSION_FILE))).get('version') if inside else None
    found = problems(files, current, previous)
    for problem in found:
        print('::error::' + problem)
    if not found:
        print('Version coherent: %s' % current)
    return 1 if found else 0


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1]))
