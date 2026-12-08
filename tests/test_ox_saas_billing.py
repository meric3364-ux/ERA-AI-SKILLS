import unittest
import tempfile
import json
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools"))
import ox_saas_billing as b
class BillingTests(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.db=Path(tmp.name)/"billing.db"
        b.initialize(self.db)
        b.create_subscription(self.db,"sub_a","tenant_a","starter")
        b.create_subscription(self.db,"sub_b","tenant_b","professional")
        self.secret=b"x"*32
    def event(self,**changes):
        e=dict(id="event1",subscription="sub_a",sequence=1,type="payment_succeeded",amount_minor=1900,currency="USD",mode="synthetic")
        e.update(changes)
        return json.dumps(e,sort_keys=True).encode()
    def ingest(self,body,stamp=1000,now=1000):
        return b.ingest(self.db,body,stamp,b.signature(body,stamp,self.secret),self.secret,now)
    def test_success_duplicate_reconciliation(self):
        body=self.event()
        self.assertEqual(self.ingest(body),"active")
        self.assertEqual(self.ingest(body),"duplicate")
        self.assertEqual(b.reconcile(self.db,"tenant_a"),[("USD",1900,1)])
        self.assertEqual(b.reconcile(self.db,"tenant_b"),[])
    def test_signature_and_expiry(self):
        with self.assertRaises(ValueError):
            b.ingest(self.db,self.event(),1000,"0"*64,self.secret,1000)
        with self.assertRaises(ValueError):
            self.ingest(self.event(),now=1301)
    def test_amount_currency_mode_sequence(self):
        for change in (dict(amount_minor=1),dict(currency="EUR"),dict(mode="live"),dict(sequence=2)):
            with self.assertRaises(ValueError): self.ingest(self.event(**change))
        self.assertEqual(b.reconcile(self.db,"tenant_a"),[])
    def test_state_transitions(self):
        self.assertEqual(self.ingest(self.event(type="payment_failed")),"past_due")
        self.assertEqual(self.ingest(self.event(id="event2",sequence=2)),"active")
        self.assertEqual(self.ingest(self.event(id="event3",sequence=3,type="subscription_canceled",amount_minor=0)),"canceled")
        with self.assertRaises(ValueError): self.ingest(self.event(id="event4",sequence=4))
    def test_collision(self):
        self.ingest(self.event())
        with self.assertRaises(ValueError): self.ingest(self.event(type="payment_failed"))
if __name__=="__main__": unittest.main()
