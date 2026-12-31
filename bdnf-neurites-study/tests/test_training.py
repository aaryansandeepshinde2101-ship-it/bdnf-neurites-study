"""Independent specification for the synthetic exercise; this does not execute Fiji."""
import unittest
from itertools import product
from src.study import ROOT


class TeachingControl(unittest.TestCase):
    def test_expected_components(self):
        p = {(24+24*i+x,32+y):220 if i<6 else 130
             for i in range(9) for x,y in product([-1,0,1], repeat=2)}
        p.update({(8,6):220, (230,50):220})
        macro = (ROOT/'fiji/threshold_check.ijm').read_text()
        for t,area,expected in [(100,4,9),(160,4,6),(100,1,11)]:
            self.assertIn(f'check({t},{area},{expected});',macro)
            unvisited = {xy for xy,v in p.items() if v>=t}
            count = 0
            while unvisited:
                queue = [unvisited.pop()]
                size = 0
                while queue:
                    x,y = queue.pop()
                    size += 1
                    for i,j in product([-1,0,1], repeat=2):
                        z = (x+i, y+j)
                        if z in unvisited:
                            unvisited.remove(z)
                            queue.append(z)
                count += int(size>=area)
            self.assertEqual(count,expected)
