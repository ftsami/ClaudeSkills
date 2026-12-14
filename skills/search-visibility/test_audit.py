from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from audit import audit

class AuditTests(unittest.TestCase):
    def setUp(self):
        temp=TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.xml=Path(temp.name)/'test.xml'
        self.csv=self.xml.with_suffix('.csv')
        self.xml.write_text(Path('sample.xml').read_text())
    def test_example(self):
        report=audit(self.xml,'sample.csv')
        self.assertEqual(report['counts'],{'review_status_301':1,'sitemap_noindex':1,
            'no_crawl_evidence':1,'review_for_inclusion':1})
        self.assertEqual(report['matched'],3)
    def test_clean(self):
        self.assertEqual(audit(self.xml)['issues'],[])
    def test_canonical(self):
        self.csv.write_text('url,status,canonical,inlinks\nhttps://example.com/,200,https://example.com/new,0\n')
        self.assertEqual(audit(self.xml,self.csv)['counts'],
                         {'canonical_differs':1,'check_internal_discovery':1,'no_crawl_evidence':3})
    def test_index(self):
        self.xml.write_text('<sitemapindex><sitemap><loc>https://example.com/map.xml</loc></sitemap></sitemapindex>')
        self.assertEqual(audit(self.xml,'sample.csv')['children'],['https://example.com/map.xml'])
    def test_duplicate(self):
        self.xml.write_text(self.xml.read_text().replace('/old<','/<'))
        self.assertEqual(audit(self.xml)['counts'],{'duplicate_location':1})
    def test_bad_csv(self):
        self.csv.write_text('missing,columns\n')
        with self.assertRaises(ValueError):
            audit(self.xml,self.csv)
    def test_dtd(self):
        self.xml.write_text('<!DOCTYPE urlset><urlset/>')
        with self.assertRaises(ValueError):
            audit(self.xml)
