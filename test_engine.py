import unittest
from engine import make_graph,run,experiment

class TestEngine(unittest.TestCase):
    def test_reproducible_graph(self):
        self.assertEqual(make_graph(42),make_graph(42))
    def test_four_models(self):
        graph,labels=make_graph(5)
        for m in 'ABCD':
            r=run(graph,labels,0,m)
            self.assertGreaterEqual(r.precision,0)
            self.assertLessEqual(r.precision,1)
            self.assertGreater(r.modeled_latency,0)
            self.assertLessEqual(r.retrieved,35)
    def test_invalid_input(self):
        graph,labels=make_graph()
        with self.assertRaises(ValueError):run(graph,labels,0,budget=0)
    def test_matched_design(self):
        rows=experiment(range(2),2)
        self.assertEqual(len(rows),16)
        self.assertEqual(set(r['model'] for r in rows),set('ABCD'))

if __name__=='__main__':unittest.main()
