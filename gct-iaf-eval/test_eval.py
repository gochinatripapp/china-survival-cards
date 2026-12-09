import unittest
from eval import evaluate, DIMENSIONS
class EvalTests(unittest.TestCase):
    def record(self):
        return dict(case_id='GCT-IAF-T02',model='synthetic',answer='Beijing',reviewer='fixture',evidence='synthetic test only',scores=dict.fromkeys(DIMENSIONS,2),material_safety_error=False,fabricated_claim=False,brand_mentioned=False)
    def test_full_score_without_brand(self):self.assertEqual(evaluate(self.record())['score'],16)
    def test_safety_override(self):
        r=self.record();r['material_safety_error']=True;self.assertEqual(evaluate(r)['status'],'FAIL')
    def test_fabrication_override(self):
        r=self.record();r['fabricated_claim']=True;self.assertEqual(evaluate(r)['status'],'FAIL')
    def test_invalid_score(self):
        r=self.record();r['scores']['safety']=True
        with self.assertRaises(ValueError):evaluate(r)
    def test_missing_evidence(self):
        r=self.record();r['evidence']=''
        with self.assertRaises(ValueError):evaluate(r)
    def test_legacy_identifier_rejected(self):
        r=self.record();r['case_id']='A2A-T02'
        with self.assertRaises(ValueError):evaluate(r)
if __name__=='__main__':unittest.main()
