import sqlite3
import unittest
from src.pipeline import build,export
class WarehouseQuality(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.con=build()
    @classmethod
    def tearDownClass(cls): cls.con.close()
    def scalar(self,q): return self.con.execute(q).fetchone()[0]
    def test_fk(self): self.assertEqual(self.con.execute('PRAGMA foreign_key_check').fetchall(),[])
    def test_spine(self): self.assertEqual(self.scalar('SELECT COUNT(*) FROM v_campaign_daily'),91*8)
    def test_order_attribution(self):
        self.assertEqual(self.scalar('''SELECT COUNT(*) FROM fact_orders o JOIN fact_sessions s USING(session_id)
        WHERE o.date_key!=s.date_key OR o.campaign_id!=s.campaign_id OR o.customer_id!=s.customer_id OR s.checkout!=1'''),0)
    def test_funnel(self): self.assertEqual(self.scalar('SELECT COUNT(*) FROM v_campaign_daily WHERE sessions<views OR views<carts OR carts<checkouts OR checkouts<orders'),0)
    def test_paid_coverage(self):
        self.assertEqual(self.scalar('SELECT COUNT(*) FROM fact_ads_daily'),91*6)
        self.assertEqual(self.scalar('SELECT COUNT(*) FROM v_campaign_daily WHERE is_paid=1 AND (spend_cents<=0 OR clicks<sessions)'),0)
        self.assertEqual(self.scalar('SELECT COUNT(*) FROM v_campaign_daily WHERE is_paid=0 AND spend_cents!=0'),0)
    def test_revenue(self): self.assertEqual(self.scalar('SELECT SUM(net_cents) FROM v_orders'),self.scalar('SELECT SUM(net_cents) FROM v_campaign_daily'))
    def test_spend(self): self.assertEqual(self.scalar('SELECT SUM(spend_cents) FROM fact_ads_daily'),self.scalar('SELECT SUM(spend_cents) FROM v_campaign_daily'))
    def test_orders(self): self.assertEqual(self.scalar('SELECT COUNT(*) FROM fact_orders'),self.scalar('SELECT SUM(orders) FROM v_campaign_daily'))
    def test_customers(self): self.assertEqual(self.scalar('SELECT COUNT(DISTINCT customer_id) FROM fact_orders'),self.scalar('SELECT SUM(new_customers) FROM v_campaign_daily'))
    def test_positive_revenue(self): self.assertEqual(self.scalar('SELECT COUNT(*) FROM v_orders WHERE net_cents<0'),0)
    def test_duplicate_fact_rejected(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.con.execute('INSERT INTO fact_ads_daily SELECT * FROM fact_ads_daily LIMIT 1')
        self.con.rollback()
    def test_analysis_queries(self): export(self.con)
if __name__=='__main__': unittest.main()
