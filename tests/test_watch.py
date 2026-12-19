import ast
import contextlib
import io
import unittest
from pathlib import Path

SOURCE=next(Path(__file__).resolve().parents[1].glob('*.py'))
TREE=ast.parse(SOURCE.read_text(encoding='utf-8-sig'))
CLASS=next(node for node in TREE.body if isinstance(node,ast.ClassDef))
NAMESPACE={}
exec(compile(ast.Module(body=[CLASS],type_ignores=[]),str(SOURCE),'exec'),NAMESPACE)
Watch=NAMESPACE[CLASS.name]

class WatchTests(unittest.TestCase):
    def test_attributes(self):
        obj=Watch('Fictional','Demo-01',2020,'Blue',30)
        self.assertEqual(obj.marka,'Fictional')
        self.assertEqual(obj.rozmiar,30)
    def test_representative_method_output(self):
        obj=Watch('Fictional','Demo-01',2020,'Blue',30)
        stream=io.StringIO()
        with contextlib.redirect_stdout(stream):
            obj.producent();obj.wyprodukowanie();obj.barwa();obj.wielkosc()
        self.assertIn('Fictional',stream.getvalue())
        self.assertIn('Demo-01',stream.getvalue())
    def test_original_class_present(self):
        self.assertEqual(CLASS.name,'Zegarek')
