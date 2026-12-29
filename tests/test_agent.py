import unittest
from agent import origin,sanitize
class Tests(unittest.TestCase):
 def test_allowlist(self): self.assertEqual(sanitize([{"name":"gw","secret":"x"}]),[{"name":"gw"}])
 def test_empty(self): self.assertEqual(sanitize([]),[])
 def test_https(self): self.assertEqual(origin("https://example.com/"),"https://example.com")
 def test_http_rejected(self):
  with self.assertRaises(ValueError): origin("http://example.com")
 def test_credentials_rejected(self):
  with self.assertRaises(ValueError): origin("https://u:p@example.com")
 def test_path_rejected(self):
  with self.assertRaises(ValueError): origin("https://example.com/web_api")
if __name__=="__main__": unittest.main()
