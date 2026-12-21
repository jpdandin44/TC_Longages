"""version.json must rise whenever the published site changes (run by the delivery-safety CI job)."""
import os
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
