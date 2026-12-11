# Created and owned by Shoukhin.
import unittest
from tool import search
def doc(i,v):return dict(id=i,vector=v)
def run(q,*docs,k=10):return search(dict(query=q,documents=list(docs),k=k))
class Tests(unittest.TestCase):
    def test_order(self):
        r=run([1,0],doc("negative",[-1,0]),doc("orthogonal",[0,1]),doc("positive",[1,0]))
        self.assertEqual([x["id"] for x in r["results"]],["positive","orthogonal","negative"])
        self.assertEqual([x["score"] for x in r["results"]],[1,0,-1])
    def test_tie(self):self.assertEqual(run([1],doc("b",[2]),doc("a",[3]),k=1)["results"][0]["id"],"a")
    def test_scale(self):self.assertAlmostEqual(run([1e-300,1e-300],doc("a",[1e100,1e100]))["results"][0]["score"],1)
    def test_empty(self):self.assertEqual(run([1])["results"],[])
    def test_k(self):self.assertEqual(len(run([1],doc("a",[1]),doc("b",[-1]),k=1)["results"]),1)
    def test_invalid_query(self):
        for q in ([],[0],[True],[float("inf")],[float("nan")],[10**200],["a"]):
            with self.assertRaises(ValueError):run(q)
    def test_invalid_docs(self):
        for docs in ([doc("a",[0])],[doc("a",[1,2])],[doc("a",[1])]*2,[doc("",[1])]):
            with self.assertRaises(ValueError):run([1],*docs)
    def test_bad_cutoff(self):
        with self.assertRaises(ValueError):run([1],k=0)
