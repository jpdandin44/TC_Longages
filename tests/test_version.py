"""version.json must rise whenever the published site changes (run by the delivery-safety CI job)."""
import os
import re
from pathlib import Path
import subprocess
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent/'scripts'))
import check_version
from prepare_delivery import read_version


class VersionRule(unittest.TestCase):
    def test_rule(self):
        page = ['drupal/web/modules/custom/tcl_site/tcl_site.module']
        self.assertEqual(check_version.problems(page, '1.0.0', None), [])
        self.assertEqual(check_version.problems(page, '1.0.1', '1.0.0'), [])
        self.assertEqual(check_version.problems(['docs/guide.md', 'tests/test_x.py'], '1.0.0', '1.0.0'), [])
        self.assertRegex(check_version.problems(page, '1.0.0', '1.0.0')[0], 'raise version.json')
        self.assertRegex(check_version.problems(['src/index.html'], '1.0.0', '1.0.0')[0], 'raise')
        self.assertRegex(check_version.problems([], '0.9.0', '1.0.0')[0], 'lowered')
        self.assertRegex(check_version.problems([], '1.0', '1.0.0')[0], 'Invalid')
        self.assertEqual(check_version.problems([], '1.10.0', '1.9.3'), [])

    def test_list_covers_every_candidate_source_and_page_input(self):
        git = lambda *args: subprocess.check_output(['git', *args], cwd=check_version.ROOT).decode().splitlines()
        # Same selection as prepare_delivery._build_candidate for versioned Drupal sources.
        drupal = [p for p in git('ls-files', '--', 'drupal') if p in ('drupal/composer.json', 'drupal/composer.lock')
                  or p.startswith('drupal/web/') or p == 'drupal/config/settings.hosting.example.php']
        self.assertTrue(drupal)
        self.assertEqual([p for p in drupal if not check_version.shipped([p])], [])
        # Modules imported by the page builders, followed transitively.
        root, todo, seen = check_version.ROOT, ['scripts/build-officiel.mjs', 'scripts/build-drupal-public-pages.mjs'], set()
        while todo:
            name = todo.pop()
            if name in seen:
                continue
            seen.add(name)
            text = (root/name).read_text(encoding='utf-8')
            for target in re.findall(r"""(?:from\s*|import\()\s*['"](\.{1,2}/[^'"]+)['"]""", text):
                todo.append(os.path.normpath(os.path.join(os.path.dirname(name), target)).replace(os.sep, '/'))
        self.assertEqual(sorted(p for p in seen if not check_version.shipped([p])), [])
        self.assertTrue(check_version.shipped(['data/correctif-tarifs-adultes.json']))
        self.assertFalse(check_version.shipped(['data/officiel-manifest.json', 'drupal/bin/configure-support-local.php']))

    def test_repository_against_its_base(self):
        """Pull request: base branch; push on main: previous commit; locally: origin/main if fetched."""
        read_version()
        git = lambda *args: subprocess.run(['git', *args], cwd=check_version.ROOT, capture_output=True)
        if os.environ.get('GITHUB_BASE_REF'):
            base = git('merge-base', 'HEAD', 'origin/' + os.environ['GITHUB_BASE_REF']).stdout.decode().strip()
        elif os.environ.get('GITHUB_REF') == 'refs/heads/main':
            base = 'HEAD~1'
        else:
            base = 'origin/main'
        if git('rev-parse', '--verify', '--quiet', base).returncode != 0:
            self.skipTest('Base %s unavailable in this checkout.' % base)
        self.assertEqual(check_version.main(base), 0)


if __name__ == '__main__':
    unittest.main()
