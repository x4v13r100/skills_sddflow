# Plantillas de spec (según el tipo de trabajo)

Usa solo la sección del prefijo activo.

## Regla de título y nombre de archivo (todas las plantillas)

**Regla de título (obligatoria, sin excepción):** el título (`#`) de todo
archivo de spec SIEMPRE es un comando `SDD-<tipo>: <pedido>`, nunca un
nombre inventado. El identificador va en el nombre del archivo, no en el
título.

**`<id>` en nombres de archivo (spec, PR, cierre, pruebas manuales,
respuesta a revisión):** es el id del ticket de ClickUp
(`SPEC-BUGFIX-86bcx9h4p.md`); sin ticket, la descripción corta de la rama
(`SPEC-BUGFIX-timeout-llamadas-noti.md`). Nunca un número consecutivo: dos
devs en ramas paralelas generarían el mismo nombre.
- Si el usuario escribió el prefijo, el título es su mensaje tal cual, sin
  editar.
- Si pidió la spec de otra forma (sin prefijo, en varios mensajes, o con
  "haz una spec de..."), construye el título eligiendo el prefijo correcto
  según el tipo de trabajo y resumiendo el pedido real en una sola línea.
  Nunca dejes el placeholder ni uses un nombre genérico.
- El título sirve como comando exacto para re-disparar o retomar esa spec
  después, así que debe quedar completo y accionable, no un fragmento.

Ej. con prefijo literal: `# SDD-agregar: quiero agregar un endpoint que
permita marcar varias tareas como completadas a la vez`.

Los criterios de aceptación van numerados (`AC-1`, `AC-2`…): cada test cita el suyo en el nombre o en un marker
(`test_ac3_rechaza_fecha_invalida`, `@pytest.mark.ac("AC-3")`, `it("AC-3 ...")`), y `scripts/trace_ac.py` comprueba que
ninguno quede sin test. Marca `[manual]` solo lo que no se puede probar con un test (revisión, rollback, un
documento); se verifica en el cierre. `SDD-investigacion` no lleva tests ni pasa por `trace_ac.py`.

Toda spec (salvo `SDD-investigacion`) lleva bajo el ticket la línea `**Nivel:** liviano|completo — motivo` (ver "Nivel del trabajo" en `SKILL.md`).
En nivel liviano, la spec se queda con título, cabecera, problema (o comportamiento actual y esperado), acceptance
criteria y fuera de alcance; el resto de las secciones se omite.

## SDD-agregar (Feature nueva)

Guarda como `docs/specs/SPEC-<id>.md`

```markdown
# SDD-agregar: [pedido del usuario, tal cual o construido]

**Ticket:** [link de ClickUp o "sin ticket" — nunca inventado] · **Rama:** `tipo/<id-ticket>/descripcion-corta`
**Nivel:** [liviano|completo] — [motivo en una línea]

## Problema
[¿Qué necesidad real resuelve esto? 1-3 líneas, sin tecnología todavía.]

## Objetivo
[Una frase concreta y verificable.]

## Alcance
- [Qué SÍ incluye esta versión]

## Fuera de alcance
- [Qué NO incluye]

## Requisitos funcionales
1. [Cada requisito numerado]

## Inputs / Outputs
- Entrada: [formato exacto]
- Salida: [formato exacto]

## Manejo de errores
- [Caso de error] → [respuesta esperada]

## Seguridad
- [Qué validar, qué NO exponer]

## Acceptance Criteria
- [ ] AC-1: [Cada criterio debe poder convertirse directamente en un test]
```

## SDD-bug (Bugfix)

Guarda como `docs/specs/SPEC-BUGFIX-<id>.md`

```markdown
# SDD-bug: [pedido del usuario, tal cual o construido]

**Ticket:** [link de ClickUp o "sin ticket" — nunca inventado] · **Rama:** `tipo/<id-ticket>/descripcion-corta`
**Nivel:** [liviano|completo] — [motivo en una línea]

## Comportamiento actual (el bug)
[Qué está pasando que no debería. Input exacto → output incorrecto observado.]

## Comportamiento esperado
[Qué debería pasar con ese mismo input.]

## Causa raíz (si ya se conoce)
[Qué archivo/función está fallando y por qué. Si no se sabe aún, dejar
"por investigar" — investigarlo es parte del plan.]

## Alcance del fix
- [Qué se va a tocar]

## Fuera de alcance
- [Qué NO se va a tocar aunque se vea relacionado]

## Test de regresión
- [ ] Existe un test que reproduce el bug ANTES del fix (debe fallar); su salida en rojo va al CIERRE
- [ ] Ese mismo test pasa DESPUÉS del fix
- [ ] Los tests existentes que ya pasaban siguen pasando

## Acceptance Criteria
- [ ] AC-1: [Input específico] → [output correcto esperado]
- [ ] AC-2: [manual] No se modificó código fuera del alcance declarado
```

## SDD-refactor

Guarda como `docs/specs/SPEC-REFACTOR-<id>.md`

```markdown
# SDD-refactor: [pedido del usuario, tal cual o construido]

**Ticket:** [link de ClickUp o "sin ticket" — nunca inventado] · **Rama:** `tipo/<id-ticket>/descripcion-corta`
**Nivel:** [liviano|completo] — [motivo en una línea]

## Motivo
[Por qué hace falta, no "porque sí".]

## Comportamiento actual (debe permanecer IDÉNTICO)
[Inputs/outputs de referencia que no deben cambiar.]

## Qué se va a cambiar
- [Estructura interna, nombres, organización de archivos, etc.]

## Qué NO se va a cambiar
- [El comportamiento externo/API pública]

## Riesgo
- [Qué tan cubierto está esto por tests existentes ANTES de tocar nada.
  Si no hay cobertura, el primer paso del plan es escribir tests de
  caracterización antes de refactorizar.]

## Acceptance Criteria
- [ ] AC-1: Todos los tests que pasaban ANTES siguen pasando DESPUÉS, sin
      modificarlos
- [ ] AC-2: El comportamiento observable es idéntico antes y después
- [ ] AC-3: [manual] Ponytail Review confirma reducción de complejidad/duplicación
```

## SDD-migracion

Guarda como `docs/specs/SPEC-MIGRACION-<id>.md`

```markdown
# SDD-migracion: [pedido del usuario, tal cual o construido]

**Ticket:** [link de ClickUp o "sin ticket" — nunca inventado] · **Rama:** `tipo/<id-ticket>/descripcion-corta`
**Nivel:** [liviano|completo] — [motivo en una línea]

## Motivo
[Por qué hace falta el cambio de esquema/datos.]

## Estado actual
[Estructura/datos tal como están ahora — describe con precisión.]

## Estado deseado
[Estructura/datos después de la migración.]

## Estrategia de migración
[Pasos concretos: qué se transforma, en qué orden.]

## Plan de rollback
[Cómo revertir si algo sale mal a mitad de camino — obligatorio,
no opcional.]

## Riesgo de pérdida de datos
[Qué podría perderse o corromperse, y cómo se mitiga (backup previo,
ejecución en transacción, etc.)]

## Validación
- [ ] Conteo de registros antes == después (o la diferencia esperada,
      documentada)
- [ ] Muestra de registros verificada manualmente
- [ ] Se ejecutó primero en un entorno de prueba/copia, no en producción directo

## Fuera de alcance
- [Qué no se toca en esta migración]

## Acceptance Criteria
- [ ] AC-1: Los datos migrados cumplen el estado deseado descrito arriba
- [ ] AC-2: No se perdió ningún registro que no debía perderse
- [ ] AC-3: [manual] El rollback fue probado y funciona
```

## SDD-optimizacion

Guarda como `docs/specs/SPEC-OPTIMIZACION-<id>.md`

```markdown
# SDD-optimizacion: [pedido del usuario, tal cual o construido]

**Ticket:** [link de ClickUp o "sin ticket" — nunca inventado] · **Rama:** `tipo/<id-ticket>/descripcion-corta`
**Nivel:** [liviano|completo] — [motivo en una línea]

## Problema de rendimiento
[Medición actual concreta: tiempo, cantidad de queries, uso de memoria,
etc. No "es lento" — un número.]

## Objetivo medible
[Meta concreta: "de 8s a menos de 1s", "de 200 queries a menos de 10".]

## Alcance
- [Qué parte del sistema se toca]

## Fuera de alcance
- [Qué no se toca, aunque también sea lento]

## Método de medición
[Cómo se va a medir el "antes" y el "después" de forma reproducible.]

## Riesgo de regresión funcional
[La optimización no debe cambiar el resultado, solo la velocidad —
cómo se va a confirmar eso.]

## Acceptance Criteria
- [ ] AC-1: La métrica objetivo se cumple (número concreto)
- [ ] AC-2: Los tests funcionales existentes siguen pasando sin modificar
- [ ] AC-3: El resultado (no solo la velocidad) es idéntico antes y después
```

## SDD-tests

Guarda como `docs/specs/SPEC-TESTS-<id>.md`

```markdown
# SDD-tests: [pedido del usuario, tal cual o construido]

**Ticket:** [link de ClickUp o "sin ticket" — nunca inventado] · **Rama:** `tipo/<id-ticket>/descripcion-corta`
**Nivel:** [liviano|completo] — [motivo en una línea]

## Código sin cobertura
[Qué módulo o función no tiene tests actualmente.]

## Motivo
[Por qué es riesgoso no tener tests aquí — ej: "se toca seguido y no
hay forma de saber si algo se rompió".]

## Comportamiento actual a documentar
[Qué hace hoy el código, tal cual es (aunque tenga bugs conocidos —
esos se documentan como "comportamiento actual", no se corrigen aquí).]

## Alcance
- [Qué funciones/casos se van a cubrir]

## Fuera de alcance
- [Cambios al código de producción — NO se tocan en este trabajo.
  Si se encuentra un bug, se anota para un SDD-bug aparte.]

## Acceptance Criteria
- [ ] AC-1: Cada función listada en el alcance tiene al menos un test
- [ ] AC-2: [manual] Los tests documentan el comportamiento actual (no el ideal)
- [ ] AC-3: Los tests pasan contra el código sin modificar
- [ ] AC-4: [manual] Se anotaron los bugs encontrados (si los hay) como hallazgos,
      sin corregirlos en este trabajo
```

## SDD-investigacion

Guarda como `docs/specs/SPEC-INVESTIGACION-<id>.md`

```markdown
# SDD-investigacion: [pedido del usuario, tal cual o construido]

**Ticket:** [link de ClickUp o "sin ticket" — nunca inventado] · **Rama:** `tipo/<id-ticket>/descripcion-corta`

## Pregunta
[Qué decisión hay que tomar, formulada como pregunta concreta.]

## Contexto
[Por qué hace falta decidir esto ahora.]

## Opciones a comparar
1. [Opción A]
2. [Opción B]
[...]

## Criterio de comparación
[Con qué se va a medir cada opción: rendimiento, simplicidad, costo,
tiempo de desarrollo, madurez de la herramienta, etc.]

## Fuera de alcance
- No se implementa la solución final en este trabajo, solo se investiga
  y se recomienda

## Timebox
[Tiempo máximo dedicado a esta investigación antes de decidir con lo
que se tenga.]

## Entregable
Documento en `docs/investigaciones/` con: hallazgos por opción,
comparación según el criterio, y recomendación final.

## Acceptance Criteria
- [ ] AC-1: Cada opción fue evaluada contra el mismo criterio
- [ ] AC-2: Hay una recomendación clara, no solo una lista de pros/contras
- [ ] AC-3: La recomendación es accionable (el siguiente paso es claro)
```

## SDD-revision (Atender el comentario de un PR)

Guarda como `docs/specs/SPEC-REVISION-<id>.md`

```markdown
# SDD-revision: [pedido del usuario, tal cual o construido]

**Ticket:** [link de ClickUp o "sin ticket" — nunca inventado] · **Rama:** `tipo/<id-ticket>/descripcion-corta`
**Nivel:** [liviano|completo] — [motivo en una línea]

## Origen
- PR / rama: [#N y nombre de la rama]
- Comentario revisado: [URL, autor, fecha y commit que revisó]
- Resultado del revisor: [PASS / FAIL y resumen en una línea]

## Hallazgos
| # | Sev. | Qué dice el revisor | Verificación propia (evidencia) | Decisión | Acción |
|---|---|---|---|---|---|
| 1 | [Alta/Media/Baja] | [afirmación, tal cual] | [qué reproduje o grepé, no "creo que"] | Corregir / Rechazar / Requiere decisión / Aceptado por diseño | [qué se hará] |

## Pendientes que no son código
- [Decisión de producto, backfill de datos, confirmación del equipo: la
  pregunta concreta y quién la responde. NO se codifican aquí.]

## Fuera de alcance
- [Hallazgos que se dejan para otro trabajo, con el motivo]

## Acceptance Criteria
- [ ] AC-1: [manual] Todo hallazgo del comentario tiene una decisión (ninguno queda sin tratar)
- [ ] AC-2: Cada hallazgo "Corregir" tiene un test que falla antes del fix y pasa después
- [ ] AC-3: [manual] Cada hallazgo "Rechazar" tiene evidencia reproducible, no solo argumentos
- [ ] AC-4: [manual] Los "Pendientes que no son código" quedan redactados como pregunta concreta
- [ ] AC-5: [manual] Hay una respuesta al revisor lista para pegar (`docs/prs/RESPUESTA-REVISION-<id>.md`)
```
