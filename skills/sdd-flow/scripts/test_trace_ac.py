"""Tests de trace_ac.py. Uso: python skills/sdd-flow/scripts/test_trace_ac.py"""
import os
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import trace_ac  # noqa: E402

SPEC = """# SDD-bug: fechas

## Acceptance Criteria
- [ ] AC-1: '2026-13-45' se rechaza
- [x] AC-2: '2026-01-31' se acepta
- [ ] **AC-3**: el error dice el formato esperado
"""


class Proyecto:
    def __init__(self, spec, tests):
        self.dir = tempfile.mkdtemp()
        self.spec = os.path.join(self.dir, "SPEC-1.md")
        with open(self.spec, "w", encoding="utf-8") as f:
            f.write(spec)
        self.tests = os.path.join(self.dir, "tests")
        os.makedirs(self.tests)
        for nombre, contenido in tests.items():
            with open(os.path.join(self.tests, nombre), "w", encoding="utf-8") as f:
                f.write(contenido)


class TestMatriz(unittest.TestCase):
    def test_todos_los_ac_con_test_sale_0(self):
        p = Proyecto(SPEC, {
            "test_fechas.py": "def test_ac1_rechaza():\n    pass\n\ndef test_ac2_acepta():\n    pass\n",
            "fechas.spec.ts": 'it("AC-3 explica el formato", () => {})\n',
        })
        codigo, lineas = trace_ac.matriz(p.spec, [p.tests])
        self.assertEqual(codigo, 0)
        self.assertIn("Los 3 AC tienen al menos un test.", lineas)

    def test_un_ac_sin_test_sale_1_y_lo_nombra(self):
        p = Proyecto(SPEC, {"test_fechas.py": "def test_ac1_x(): pass\n@pytest.mark.ac(\"AC-2\")\ndef test_y(): pass\n"})
        codigo, lineas = trace_ac.matriz(p.spec, [p.tests])
        self.assertEqual(codigo, 1)
        self.assertIn("| AC-3 | **SIN TEST** |", lineas)
        self.assertIn("Faltan tests para: AC-3", lineas)

    def test_spec_sin_ac_numerados_sale_2(self):
        p = Proyecto("## Acceptance Criteria\n- [ ] algo sin número\n", {"test_a.py": "def test_ac1(): pass\n"})
        self.assertEqual(trace_ac.matriz(p.spec, [p.tests])[0], 2)

    def test_frontera_no_confunde_numeros_ni_palabras(self):
        p = Proyecto(SPEC, {"test_x.py": "def test_ac10_otro(): pass\nback1 = abstract2 = 'pac3'\n"})
        codigo, lineas = trace_ac.matriz(p.spec, [p.tests])
        self.assertEqual(codigo, 1)
        self.assertIn("| AC-1 | **SIN TEST** |", lineas)
        self.assertTrue(any("AC-10" in l for l in lineas if l.startswith("Tests que citan")))

    def test_ac_manual_no_cuenta_como_faltante(self):
        p = Proyecto(SPEC.replace("AC-3**: el", "AC-3**: [manual] el"), {"test_f.py": "def test_ac1(): pass\ndef test_ac2(): pass\n"})
        codigo, lineas = trace_ac.matriz(p.spec, [p.tests])
        self.assertEqual(codigo, 0)
        self.assertIn("| AC-3 | manual (se verifica en el cierre) |", lineas)

    def test_solo_mira_archivos_de_test(self):
        p = Proyecto(SPEC, {"fechas.py": "# AC-1 AC-2 AC-3\n"})
        self.assertEqual(trace_ac.matriz(p.spec, [p.tests])[0], 1)


class TestLineaDeComandos(unittest.TestCase):
    def correr(self, *args):
        script = os.path.join(os.path.dirname(os.path.abspath(__file__)), "trace_ac.py")
        return subprocess.run([sys.executable, script, *args], capture_output=True, text=True)

    def test_ruta_inexistente_o_sin_argumentos_sale_2(self):
        self.assertEqual(self.correr("no-existe.md", "tests").returncode, 2)
        self.assertEqual(self.correr().returncode, 2)

    def test_imprime_la_matriz(self):
        p = Proyecto(SPEC, {"test_f.py": "def test_ac1(): pass\ndef test_ac2(): pass\ndef test_ac3(): pass\n"})
        r = self.correr(p.spec, p.tests)
        self.assertEqual(r.returncode, 0)
        self.assertIn("| AC-2 |", r.stdout)


if __name__ == "__main__":
    unittest.main()
