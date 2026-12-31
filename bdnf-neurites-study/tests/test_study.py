"""Independent checks against the input tables and published summaries."""
import csv
import json
import shutil
import unittest
from collections import Counter
from pathlib import Path
from statistics import mean, median
from tempfile import TemporaryDirectory

from src.study import ROOT, load, run
from src.explorer import build


class Study(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = TemporaryDirectory()
        cls.out = Path(cls.tmp.name) / 'results'
        cls.tables = load()
        cls.s = run(cls.out)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def read(self, key):
        with (self.out / (key+'.csv')).open(newline='') as f:
            return list(csv.DictReader(f))

    def test_damaged_input_rejected(self):
        with TemporaryDirectory() as tmp:
            d = Path(tmp)/'test'
            shutil.copytree(ROOT/'data', d)
            with (d/'2C.json').open('a') as f:
                f.write(' ')
            with self.assertRaisesRegex(ValueError, 'input changed'):
                load(d)

    def test_figures_and_counts(self):
        self.assertEqual(len(self.tables), 9)
        self.assertEqual(sum(map(len, self.tables.values())), 4608)
        checks = self.read('published_check')
        self.assertEqual(len(checks), 8)
        for r in checks:
            self.assertEqual(r['rounding_match'], 'yes')
            self.assertEqual(r['n_target'], r['n_seen'])
        self.assertEqual(Counter(int(r[4]) for r in self.tables['2C']), {1:613,3:529})

    def test_equal_lines_from_raw_values(self):
        scores = {}
        for line in [11,13,14,16]:
            v = [r for r in self.tables['2C'] if int(r[2])==line]
            changes = []
            for b in sorted(set(int(r[3]) for r in v)):
                c,t = [[r[5] for r in v if int(r[3])==b and int(r[4])==a] for a in [1,3]]
                if not t or not c:
                    continue
                changes.append(mean(t)-mean(c))
            scores[line] = mean(changes)
        self.assertAlmostEqual(mean(scores.values()), self.s['mean_difference'], places=12)
        self.assertAlmostEqual(mean(scores.values()), .963641729556)
        self.assertGreater(min(scores.values()), 0)
        for line, v in zip(scores, self.s['omit_line']):
            self.assertAlmostEqual(v, mean(d for k,d in scores.items() if k != line))

    def test_matched_batches(self):
        data = self.read('batches')
        unmatched = [(r['line'],r['batch'],int(r['n_control'])) for r in data if not r['delta']]
        self.assertEqual(unmatched, [('13','4',45),('14','2',45)])
        self.assertEqual(len(data), 13)
        self.assertEqual(sum(float(r['delta'])>0 for r in data if r['delta']),10)
        self.assertEqual(len(self.s['omit_batch']), 11)
        self.assertGreater(min(self.s['omit_batch']),0)
        self.assertEqual(self.s['sign_reference'], [2,16])

    def test_time_and_composition(self):
        self.assertEqual(self.s['time_groups'], [[11,1],[13,1],[16,1],[16,2]])
        self.assertEqual(self.s['anchor']['S2G'], [998,998])
        self.assertEqual(sum(int(r['n_48']) for r in self.read('time_coverage')),170)
        groups = [r for r in self.read('time') if r['level']=='batch']
        self.assertEqual(len(groups),4)
        self.assertTrue(all(float(r['d24'])>float(r['d48'])>0 for r in groups))
        a,b,d = self.s['time_deltas']
        self.assertAlmostEqual(b-a,d)
        self.assertAlmostEqual(d,-0.10074253016)
        steps = self.read('coverage_steps')
        self.assertAlmostEqual(sum(float(i['change_from_previous']) for i in steps[1:]),
                               b-self.s['mean_difference'])

    def test_count_over_length(self):
        x = self.tables['S2F'][0]
        self.assertAlmostEqual(9/8.114,x[9])
        self.assertAlmostEqual(4/4.404,x[10])
        self.assertEqual(len(self.read('recalculated')),360)
        self.assertLess(self.s['max_error_S2F'],1e-10)
        self.assertEqual(self.s['marker_ratios'],2700)

    def test_missing_is_not_zero(self):
        r = [int(v['source_row']) for v in self.read('sholl_flags') if v['observed_radii']=='0']
        self.assertEqual(r,[86,94,127])
        a,b = [float(i['intersections']) for i in self.read('sholl_sensitivity') if i['arm']=='1']
        self.assertLess(a,b)

    def test_saved_results_rebuild(self):
        for f in self.out.iterdir():
            self.assertEqual(f.read_text(encoding='utf8'), (ROOT/'results'/f.name).read_text(encoding='utf8'),f.name)
        page = self.out/'index.html'
        build(self.tables,page)
        self.assertEqual(page.read_text(encoding='utf8'),(ROOT/'explore.html').read_text(encoding='utf8'))


if __name__ == '__main__':
    unittest.main()
