"""Matriz criterio de aceptación → tests. Uso: python trace_ac.py docs/specs/SPEC-<id>.md tests/ [otra/carpeta ...]

Lee los AC numerados de la spec (`- [ ] AC-1: ...`) y busca en los archivos de test (nombre con "test" o "spec")
las referencias `test_ac3_...`, `ac_3`, `AC-3` o `@pytest.mark.ac("AC-3")`. Un AC marcado `[manual]` (se verifica sin test:
revisión, rollback, documento) se lista aparte y no cuenta como faltante. Imprime la matriz y termina con:
0 si cada AC tiene al menos un test, 1 si alguno no tiene, 2 si la spec no tiene AC numerados o falta una ruta.
"""
import os
import re
import sys

DEFINICION = re.compile(r"^\s*[-*]\s*\[[ xX]\]\s*\**AC-(\d+)\b(.*)$", re.MULTILINE)
REFERENCIA = re.compile(r"(?<![a-zA-Z0-9])ac[-_]?(\d+)(?![0-9])", re.IGNORECASE)
IGNORADAS = {".git", "node_modules", "__pycache__", ".venv", "venv", "dist", "build"}


def criterios(texto_spec):
    """{número de AC: True si se verifica a mano ([manual])}."""
    return {int(n): "[manual]" in resto.lower() for n, resto in DEFINICION.findall(texto_spec)}


def archivos_de_test(rutas):
    for ruta in rutas:
        if os.path.isfile(ruta):
            yield ruta
            continue
        for base, carpetas, archivos in os.walk(ruta):
            carpetas[:] = [c for c in carpetas if c not in IGNORADAS]
            for nombre in archivos:
                if re.search(r"test|spec", nombre, re.IGNORECASE):
                    yield os.path.join(base, nombre)


def referencias(rutas):
    """{número de AC: ["archivo:línea", ...]} de todo lo que mencionan los tests."""
    encontradas = {}
    for archivo in archivos_de_test(rutas):
        try:
            with open(archivo, encoding="utf-8", errors="ignore") as f:
                for i, linea in enumerate(f, 1):
                    for n in REFERENCIA.findall(linea):
                        encontradas.setdefault(int(n), []).append(f"{archivo}:{i}")
        except OSError:
            continue
    return encontradas


def matriz(spec, rutas):
    """(código de salida, líneas del reporte)."""
    with open(spec, encoding="utf-8") as f:
        acs = criterios(f.read())
    if not acs:
        return 2, [f"{spec} no tiene criterios numerados (- [ ] AC-1: ...)."]
    refs = referencias(rutas)
    lineas, faltan = ["| AC | Tests |", "|---|---|"], []
    for n in sorted(acs):
        donde = refs.get(n, [])
        if acs[n] and not donde:
            lineas.append(f"| AC-{n} | manual (se verifica en el cierre) |")
            continue
        if not donde:
            faltan.append(f"AC-{n}")
        lineas.append(f"| AC-{n} | {', '.join(donde) if donde else '**SIN TEST**'} |")
    sobran = sorted(set(refs) - set(acs))
    if sobran:
        lineas.append("")
        lineas.append("Tests que citan AC que no están en la spec: " + ", ".join(f"AC-{n}" for n in sobran))
    lineas.append("")
    lineas.append(f"Faltan tests para: {', '.join(faltan)}" if faltan else f"Los {len(acs)} AC tienen al menos un test.")
    return (1 if faltan else 0), lineas


def main(argv):
    sys.stdout.reconfigure(errors="replace")  # la consola de Windows no siempre puede mostrar "→" ni los acentos
    if len(argv) < 2:
        print(__doc__.strip())
        return 2
    spec, rutas = argv[0], argv[1:]
    for ruta in [spec, *rutas]:
        if not os.path.exists(ruta):
            print(f"No existe: {ruta}")
            return 2
    codigo, lineas = matriz(spec, rutas)
    print("\n".join(lineas))
    return codigo


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
