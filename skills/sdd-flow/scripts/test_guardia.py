"""Tests del hook guardia.py. Uso: python skills/sdd-flow/scripts/test_guardia.py"""
import json
import os
import subprocess
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import guardia  # noqa: E402


def bash(cmd, herramienta="Bash"):
    return guardia.decidir({"tool_name": herramienta, "tool_input": {"command": cmd}})


def leer(ruta):
    return guardia.decidir({"tool_name": "Read", "tool_input": {"file_path": ruta}})


class TestPideConfirmacion(unittest.TestCase):
    def test_git_que_cambia_historia_o_publica(self):
        for cmd in ["git commit -m 'x'", "git -C repo commit -am x", "git push origin feat/x",
                    "git reset --hard HEAD~1", "git reset -q --hard", "git push --force-with-lease",
                    "git commit --no-verify -m x", "cd repo && git push", 'git -C "mi repo" commit -m x',
                    'git -c user.name="A B" commit', "git --work-tree d commit", "git --no-pager commit"]:
            with self.subTest(cmd=cmd):
                self.assertIsNotNone(bash(cmd))

    def test_borrado_recursivo(self):
        for cmd in ["rm -rf build", "rm -fr build", "rm -r -f build", "rm --recursive --force build",
                    "sudo rm -Rf /tmp/x", "rm -rfv build", "rm -vrf build"]:
            with self.subTest(cmd=cmd):
                self.assertIsNotNone(bash(cmd))
        self.assertIsNotNone(bash("Remove-Item -Recurse -Force dist", "PowerShell"))

    def test_sql_que_modifica_datos_por_cliente(self):
        for cmd in ['mysql -h prod -e "DELETE FROM cosecha WHERE id=1"', "psql -c 'update lotes set area=0'",
                    'sqlite3 a.db "DROP TABLE x"', 'mysql -e "truncate cosecha"']:
            with self.subTest(cmd=cmd):
                self.assertIn("SQL", bash(cmd))

    def test_credenciales(self):
        for cmd in ["cat .env", "cat ./config/.env.production", "type .env", "Get-Content .env",
                    "cat credentials.json", "less ~/.ssh/id_rsa", "cat client_secret.json", "cat ./.env", "source .env",
                    "Get-Content -Path .env"]:
            with self.subTest(cmd=cmd):
                self.assertIsNotNone(bash(cmd))
        for ruta in ["/repo/.env", "C:\\repo\\.env.local", "/repo/secrets.yaml", "/k/server.pem"]:
            with self.subTest(ruta=ruta):
                self.assertIsNotNone(leer(ruta))
        self.assertIsNotNone(guardia.decidir({"tool_name": "Grep", "tool_input": {"pattern": "KEY", "path": "/repo/.env"}}))


class TestDejaPasar(unittest.TestCase):
    def test_comandos_inocuos(self):
        for cmd in ["git status", "git log --oneline -5", "git diff HEAD", "ls -la", "git log --grep commit",
                    "git commit-graph verify", "pytest -q", "rm archivo.txt", "rm -r build",
                    'mysql -e "SELECT * FROM cosecha"', 'grep -r "DELETE FROM" src', "cat .env.example",
                    "echo $ENVIRONMENT", "ls .envrc-backup/", "npm run build", "npm install --force",
                    "docker compose up --force-recreate", 'python -c "import secrets"', "grep -r secret src"]:
            with self.subTest(cmd=cmd):
                self.assertIsNone(bash(cmd))

    def test_lecturas_normales(self):
        for ruta in ["/repo/app.py", "/repo/.env.example", "/repo/environment.ts", "/repo/docs/secretaria.md", "/repo/utils/secrets.py"]:
            with self.subTest(ruta=ruta):
                self.assertIsNone(leer(ruta))

    def test_otras_herramientas_y_entradas_raras(self):
        self.assertIsNone(guardia.decidir({"tool_name": "Edit", "tool_input": {"file_path": ".env"}}))
        self.assertIsNone(guardia.decidir({"tool_name": "Bash"}))
        self.assertIsNone(guardia.decidir({}))


class TestProtocolo(unittest.TestCase):
    def correr(self, entrada):
        return subprocess.run([sys.executable, guardia.__file__], input=entrada, capture_output=True, text=True,
                              encoding="utf-8")

    def test_responde_ask_con_motivo(self):
        r = self.correr(json.dumps({"tool_name": "Bash", "tool_input": {"command": "git push"}}))
        salida = json.loads(r.stdout)["hookSpecificOutput"]
        self.assertEqual((r.returncode, salida["hookEventName"], salida["permissionDecision"]), (0, "PreToolUse", "ask"))
        r.stdout.encode("ascii")  # sin acentos crudos: Claude Code lo lee bien con cualquier codificación de consola
        self.assertIn("push", salida["permissionDecisionReason"])

    def test_silencio_si_no_aplica_o_la_entrada_no_es_json(self):
        for entrada in [json.dumps({"tool_name": "Bash", "tool_input": {"command": "ls"}}), "no es json", "[]"]:
            with self.subTest(entrada=entrada):
                r = self.correr(entrada)
                self.assertEqual((r.returncode, r.stdout), (0, ""))


if __name__ == "__main__":
    unittest.main()
