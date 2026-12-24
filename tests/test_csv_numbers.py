"""A cell these helpers cannot read must stop the run, never become another number."""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1] / 'scripts'


class CsvNumberTests(unittest.TestCase):
    def check(self, script, text, readable, *extra):
        with self.subTest(script=script, text=text[-40:]), tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'export.csv'
            path.write_text(text, encoding='utf-8')
            result = subprocess.run([sys.executable, '-B', SCRIPTS / script, path, *extra],
                                    capture_output=True, text=True)
            self.assertEqual(result.returncode == 0, readable, result.stdout + result.stderr)
            self.assertNotIn('Traceback', result.stderr)

    def test_spend_concentration(self):
        for cost, readable in (('1,234.56', True), ('1.234,56 €', True), ('12٫50', False), ('−12.50', False)):
            self.check('spend_concentration.py', f'Product ID,Cost,Conversions\na,"{cost}",3\n', readable,
                       '--target-cpa', '50')

    def test_variance(self):
        for cells, readable in ((['950', '1,100'], True), (['3.125', '2.950'], True),
                                (['950', '12٫50'], False), (['950', '1.100'], False)):
            rows = ''.join(f'2026-11-{day:02d},"{cells[day % 2]}"\n' for day in range(1, 13))
            self.check('variance_check.py', 'Week,Conversions\n' + rows, readable,
                       '--change-date', '2026-11-10', '--metric', 'conversions')


if __name__ == '__main__':
    unittest.main()
