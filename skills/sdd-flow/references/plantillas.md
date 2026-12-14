# Plantillas de spec (según el tipo de trabajo)

Usa solo la sección del prefijo activo. Reglas de título y nombre de archivo: ver Etapa 1 de `SKILL.md`.

## SDD-agregar (Feature nueva)

Guarda como `docs/specs/SPEC-<id>.md`

```markdown
# SDD-agregar: [pedido del usuario, tal cual o construido]

**Ticket:** [link de ClickUp o "sin ticket" — nunca inventado] · **Rama:** `tipo/<id-ticket>/descripcion-corta`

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
- [ ] [Cada criterio debe poder convertirse directamente en un test]
```

## SDD-bug (Bugfix)

Guarda como `docs/specs/SPEC-BUGFIX-<id>.md`

```markdown
# SDD-bug: [pedido del usuario, tal cual o construido]

**Ticket:** [link de ClickUp o "sin ticket" — nunca inventado] · **Rama:** `tipo/<id-ticket>/descripcion-corta`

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
- [ ] Existe un test que reproduce el bug ANTES del fix (debe fallar)
- [ ] Ese mismo test pasa DESPUÉS del fix
- [ ] Los tests existentes que ya pasaban siguen pasando

## Acceptance Criteria
- [ ] [Input específico] → [output correcto esperado]
- [ ] No se modificó código fuera del alcance declarado
```

## SDD-refactor

Guarda como `docs/specs/SPEC-REFACTOR-<id>.md`

```markdown
# SDD-refactor: [pedido del usuario, tal cual o construido]

**Ticket:** [link de ClickUp o "sin ticket" — nunca inventado] · **Rama:** `tipo/<id-ticket>/descripcion-corta`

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
- [ ] Todos los tests que pasaban ANTES siguen pasando DESPUÉS, sin
      modificarlos
- [ ] El comportamiento observable es idéntico antes y después
- [ ] Ponytail Review confirma reducción de complejidad/duplicación
```

## SDD-migracion

Guarda como `docs/specs/SPEC-MIGRACION-<id>.md`

```markdown
# SDD-migracion: [pedido del usuario, tal cual o construido]

**Ticket:** [link de ClickUp o "sin ticket" — nunca inventado] · **Rama:** `tipo/<id-ticket>/descripcion-corta`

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
- [ ] Los datos migrados cumplen el estado deseado descrito arriba
- [ ] No se perdió ningún registro que no debía perderse
- [ ] El rollback fue probado y funciona
```

## SDD-optimizacion

Guarda como `docs/specs/SPEC-OPTIMIZACION-<id>.md`

```markdown
# SDD-optimizacion: [pedido del usuario, tal cual o construido]

**Ticket:** [link de ClickUp o "sin ticket" — nunca inventado] · **Rama:** `tipo/<id-ticket>/descripcion-corta`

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
- [ ] La métrica objetivo se cumple (número concreto)
- [ ] Los tests funcionales existentes siguen pasando sin modificar
- [ ] El resultado (no solo la velocidad) es idéntico antes y después
```

## SDD-tests

Guarda como `docs/specs/SPEC-TESTS-<id>.md`

```markdown
# SDD-tests: [pedido del usuario, tal cual o construido]

**Ticket:** [link de ClickUp o "sin ticket" — nunca inventado] · **Rama:** `tipo/<id-ticket>/descripcion-corta`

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
- [ ] Cada función listada en el alcance tiene al menos un test
- [ ] Los tests documentan el comportamiento actual (no el ideal)
- [ ] Los tests pasan contra el código sin modificar
- [ ] Se anotaron los bugs encontrados (si los hay) como hallazgos,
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
- [ ] Cada opción fue evaluada contra el mismo criterio
- [ ] Hay una recomendación clara, no solo una lista de pros/contras
- [ ] La recomendación es accionable (el siguiente paso es claro)
```

## SDD-revision (Atender el comentario de un PR)

Guarda como `docs/specs/SPEC-REVISION-<id>.md`

```markdown
# SDD-revision: [pedido del usuario, tal cual o construido]

**Ticket:** [link de ClickUp o "sin ticket" — nunca inventado] · **Rama:** `tipo/<id-ticket>/descripcion-corta`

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
- [ ] Todo hallazgo del comentario tiene una decisión (ninguno queda sin tratar)
- [ ] Cada hallazgo "Corregir" tiene un test que falla antes del fix y pasa después
- [ ] Cada hallazgo "Rechazar" tiene evidencia reproducible, no solo argumentos
- [ ] Los "Pendientes que no son código" quedan redactados como pregunta concreta
- [ ] Hay una respuesta al revisor lista para pegar (`docs/RESPUESTA-REVISION-<id>.md`)
```
