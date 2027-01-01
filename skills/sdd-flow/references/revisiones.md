# Etapa 9: comandos por tipo y logs

Referencia de `SKILL.md` (sdd-flow). Las prohibiciones de `SKILL.md` aplican siempre.

## Comandos por tipo de trabajo

El comando (o los comandos) exacto depende del tipo de trabajo:

### SDD-agregar (feature)
```
/ponytail-review
/code-review medium
```

### SDD-bug (bugfix)
Revisa el parche y registra si el bug viene de deuda técnica existente:
```
/ponytail-review
/ponytail-debt
/code-review medium
```

### SDD-refactor (refactor)
Secuencia completa: dimensionar antes, confirmar después, medir al cierre.
```
/ponytail-audit       (antes de implementar, en Etapa 2/3)
/ponytail-review      (después de implementar)
/ponytail-gain        (al cerrar, evidencia medible)
/code-review medium   (después de implementar: que el comportamiento
                        externo siga IDÉNTICO, no solo que los tests
                        existentes pasen)
```

### SDD-migracion
Igual que refactor: el código de migración también puede sobre-diseñarse.
```
/ponytail-audit       (antes, sobre el script/módulo de migración)
/ponytail-review      (después de implementar)
/code-review high     (los bugs de migración de datos salen caros —
                        usa el nivel alto, no medium)
```

### SDD-optimizacion
```
/ponytail-review      (que la optimización no metió complejidad de más)
/ponytail-gain        (evidencia medible del rendimiento, no solo del código)
/code-review medium   (que la optimización no cambió el resultado, solo la velocidad)
```

### SDD-tests
```
/ponytail-review      (que los tests nuevos no dupliquen lógica entre sí)
```

### SDD-revision
Según lo que se tocó:
```
/ponytail-review
/code-review medium   (solo si se modificó código de producción; si el
                        comentario se resolvió solo con tests, basta
                        /ponytail-review)
```

### SDD-investigacion
No aplica revisión de código (no hay código productivo). Si el spike
generó código exploratorio desechable, dilo explícitamente y confirma
que no se mezcla con el repo principal.

### Si el plugin no está instalado (fallback manual, cualquier tipo)
```
¿Hay abstracciones que la spec no pedía?
¿Hay código duplicado?
¿Hay dependencias que no se usan?
¿Se implementó algo fuera del alcance de la spec?
```

### Log obligatorio de cada corrida de ponytail

La salida de `/ponytail-review`, `/ponytail-audit`, `/ponytail-debt` y
`/ponytail-gain` viene en formato comprimido
(`archivo:línea: tipo: descripción / sugerencia / net:`).
Ese formato es intencional (Ponytail aplica su propia filosofía de "menos
texto" a su propio output) — no lo dejes tal cual para el usuario.

Por cada corrida de cualquiera de estos comandos, genera un archivo en
`docs/logs/ponytail-<comando>-<fecha>.log` con esta estructura, en español:

```
LOG DE PONYTAIL — [comando ejecutado] — [fecha]
==================================================

SALIDA ORIGINAL (formato comprimido)
--------------------------------------------------
[pega aquí la salida cruda tal cual]

EXPLICACIÓN TÉCNICA
--------------------------------------------------
Por cada hallazgo:
- Qué había antes (código/decisión actual)
- Qué problema detectó y por qué importa
- Qué se propone en su lugar, explicado paso a paso
- Ventaja del cambio (qué se simplifica/ahorra)
- Riesgo o trade-off, si lo hay

ACCIÓN CONCRETA
--------------------------------------------------
[el comando o cambio exacto para aplicar la sugerencia]

CIERRE
--------------------------------------------------
[ ] Hallazgo entendido
[ ] Cambio aplicado
[ ] Tests siguen pasando después del cambio
```

**Solo en nivel completo** (en liviano, la salida va resumida en la sección "Revisiones" del
CIERRE, sin archivo). No omitas este log aunque el hallazgo parezca trivial, o aunque la
respuesta sea del tipo "Lean already. Ship." (en ese caso, el log solo
confirma que no hubo hallazgos nuevos).

### Log de `/code-review`

`/code-review` reporta con su propio formato (`ReportFindings`), no el
formato comprimido de ponytail — no hace falta traducirlo. Guarda la
salida tal cual en `docs/logs/code-review-<fecha>.log` (en liviano, resumida en el CIERRE). Si encontró
algo, aplícalo (o corre `/code-review --fix`) y vuelve a correr los
tests (Etapa 7) antes de seguir a la Etapa 10 — un hallazgo de
`/code-review` es un bug real, no una sugerencia de estilo.

## Diferencias clave entre los 8 tipos

| | ¿Comportamiento nuevo? | ¿Test ANTES de tocar código? | ¿Cambia API pública? | Revisión (ponytail = complejidad, code-review = bugs) |
|---|---|---|---|---|
| **Feature** | Sí | No (junto con el código) | Sí, es lo esperado | `/ponytail-review` → `/code-review medium` |
| **Bugfix** | No (corrige incorrecto) | Sí, debe fallar primero | No, salvo que sea parte del fix | `/ponytail-review` + `/ponytail-debt` → `/code-review medium` |
| **Refactor** | No (preserva el actual) | Sí, si no hay cobertura previa | No, salvo declarado | `/ponytail-audit` → `/ponytail-review` → `/ponytail-gain` → `/code-review medium` |
| **Migración** | No (mismos datos, otra forma) | Tests de integridad de datos | N/A (es esquema/datos) | `/ponytail-audit` → `/ponytail-review` → `/code-review high` |
| **Optimización** | No (mismo resultado, más rápido) | Benchmark antes/después | No | `/ponytail-review` + `/ponytail-gain` → `/code-review medium` |
| **Tests** | No (solo documenta el actual) | Es el propio entregable | No | `/ponytail-review` |
| **Revisión** | No (corrige o rechaza lo que pidió el revisor) | Sí en cada "Corregir": un test que falle antes | No, salvo declarado | `/ponytail-review` → `/code-review medium` (solo si tocó código de producción) |
| **Investigación** | N/A (no hay código productivo) | No aplica | N/A | No aplica |
