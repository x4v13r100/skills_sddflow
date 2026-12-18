"""Hook PreToolUse de sdd-flow: pide confirmación antes de las acciones que prohíbe SKILL.md.

Lee el evento por stdin. Si el comando (Bash o PowerShell) o la ruta (Read) cae en una prohibición, responde
permissionDecision "ask" con el motivo; si no, no imprime nada y Claude Code sigue normal. Nunca bloquea en silencio:
ante una entrada que no entiende, no dice nada y siguen valiendo las prohibiciones escritas en SKILL.md.
"""
import json
import os
import re
import sys

VALOR = r"""(?:[^\s"']|"[^"]*"|'[^']*')+"""
GIT = r"\bgit\s+(?:-[cC]\s+" + VALOR + r"\s+|--[\w-]+(?:=" + VALOR + r"|\s+" + VALOR + r")?\s+|-\w+\s+)*"
SQL_CLIENTE = r"\b(?:mysql|mariadb|psql|sqlite3|sqlcmd|bq|clickhouse-client|duckdb|mongosh)\b"
SQL_MUTANTE = r"\b(?:insert\s+into|update\s+\S+\s+set|delete\s+from|drop\s+(?:table|database|schema|index|view)|alter\s+table|truncate)\b"

COMANDOS = [
    (GIT + r"commit(?![\w-])", "git commit: el flujo solo hace commit cuando lo pides en ese mensaje"),
    (GIT + r"push(?![\w-])", "git push: cada push se confirma por separado y nunca a master"),
    (GIT + r"reset\s+(?:\S+\s+)*--hard\b", "git reset --hard descarta cambios"),
    (r"\bgit\b[^|;&]*\s--force(?:-with-lease)?\b", "git --force reescribe historia o pisa archivos"),
    (r"\bgit\b[^|;&]*\s--no-verify\b", "--no-verify se salta los hooks del repo"),
    (r"\brm\s+(?:-[a-zA-Z]*[rR][a-zA-Z]*f[a-zA-Z]*|-[a-zA-Z]*f[a-zA-Z]*[rR][a-zA-Z]*|(?:-r|--recursive)\s+(?:-f|--force)|(?:-f|--force)\s+(?:-r|--recursive))\b",
     "rm -rf borra en forma recursiva"),
    (r"\bremove-item\b(?=.*-recurse)(?=.*-force)", "Remove-Item -Recurse -Force borra en forma recursiva"),
]

SECRETOS = re.compile(
    r"(?:^|[\s/\\'\"=<])(?:\.env(?!\.(?:example|sample|template|dist)\b)(?:\.[\w-]+)?|(?:[\w-]*[._-])?secrets?\.(?:json|ya?ml|toml|env|ini|txt)"
    r"|credentials?[\w.-]*\.json|[\w.-]+\.pem|id_rsa|id_ed25519)(?=$|[\s'\";|&)>])",
    re.IGNORECASE,
)


def motivo_comando(cmd):
    for patron, motivo in COMANDOS:
        if re.search(patron, cmd, re.IGNORECASE):
            return motivo
    if re.search(SQL_CLIENTE, cmd, re.IGNORECASE) and re.search(SQL_MUTANTE, cmd, re.IGNORECASE):
        return "SQL que modifica datos: confirma la base y el entorno (¿es producción?)"
    if SECRETOS.search(cmd):
        return "el comando toca un archivo de credenciales (.env, secretos, llaves)"
    return None


def motivo_lectura(ruta):
    if SECRETOS.search(" " + os.path.basename(ruta.replace("\\", "/")) + " "):
        return "leer un archivo de credenciales (.env, secretos, llaves) requiere tu aprobación para este caso"
    return None


def decidir(evento):
    """Motivo para pedir confirmación, o None si la acción no cae en ninguna prohibición."""
    herramienta = evento.get("tool_name")
    entrada = evento.get("tool_input") or {}
    if herramienta in ("Bash", "PowerShell"):
        return motivo_comando(str(entrada.get("command") or ""))
    if herramienta == "Read":
        return motivo_lectura(str(entrada.get("file_path") or ""))
    if herramienta == "Grep":
        return motivo_lectura(str(entrada.get("path") or "")) or motivo_lectura(str(entrada.get("glob") or ""))
    return None


def main():
    try:  # cualquier fallo deja pasar en silencio: las prohibiciones escritas en SKILL.md siguen valiendo
        evento = json.load(sys.stdin)
        motivo = decidir(evento) if isinstance(evento, dict) else None
    except Exception:
        return
    if motivo:  # JSON en ASCII: la consola de Windows no siempre escribe UTF-8
        json.dump({"hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "ask",
            "permissionDecisionReason": f"sdd-flow: {motivo}",
        }}, sys.stdout)


if __name__ == "__main__":
    main()
