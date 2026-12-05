import unittest
from aws_genai.gateway import Config, request, invoke
class TestAWS(unittest.TestCase):
    def setUp(self):
        self.c = Config(frozenset({"demo"}), "guard", "1")
    def test_request(self):
        r = request(self.c, "demo", "hello", 10)
        self.assertEqual(r["guardrailConfig"]["guardrailVersion"], "1")
        self.assertEqual(r["inferenceConfig"]["maxTokens"], 10)
    def test_model(self):
        with self.assertRaises(ValueError): request(self.c,"other","hello",10)
    def test_budget(self):
        for n in (0,513):
            with self.assertRaises(ValueError): request(self.c,"demo","hello",n)
    def test_empty(self):
        with self.assertRaises(ValueError): request(self.c,"demo"," ",10)
    def test_guardrail(self):
        with self.assertRaises(ValueError): request(Config(frozenset({"demo"}),"","1"),"demo","x",1)
    def test_client(self):
        class Fake:
            def converse(self,**kwargs): return kwargs["modelId"]
        self.assertEqual(invoke(Fake(),self.c,"demo","hello",10),"demo")
