import unittest
from contract import validate
class Test(unittest.TestCase):
 def test_nested(self): self.assertEqual(validate({'type':'array','items':{'type':'integer'}},[1,2]),[])
 def test_bool(self): self.assertTrue(validate({'type':'integer'},True))
 def test_required(self): self.assertTrue(validate({'type':'object','required':['id']},{}))
 def test_unknown(self):
  with self.assertRaises(ValueError): validate({'type':'string','pattern':'x'},'x')
 def test_extra(self): self.assertTrue(validate({'type':'object','additionalProperties':False},{'x':1}))
 def test_bounds(self): self.assertTrue(validate({'type':'number','minimum':2},1))
 def test_large_integer(self): self.assertEqual(validate({'type':'integer','minimum':0},10**400),[])
