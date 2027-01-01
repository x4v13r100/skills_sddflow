# Etapa 11 y paso final: plantillas del cierre y de las pruebas manuales

Referencia de `SKILL.md` (sdd-flow). Las prohibiciones de `SKILL.md` aplican siempre.

Genera un archivo `docs/closed/CIERRE-PROYECTO-<id>.md` (o
`docs/closed/CIERRE-INVESTIGACION-<id>.md` para spikes) con esta plantilla:

```markdown
# Cierre [Proyecto/Investigación] <id>

## Tipo de trabajo
[SDD-agregar / SDD-bug / SDD-refactor / SDD-migracion /
SDD-optimizacion / SDD-tests / SDD-investigacion / SDD-revision]
Nivel: [liviano / completo; no aplica en SDD-investigacion]

## Estado de las etapas
[Tabla o lista de las etapas aplicables, todas en verde]

## Trazabilidad AC → test
[La matriz de `trace_ac.py` de la Etapa 6, y cómo se verificó cada AC
`[manual]`; omitir en SDD-investigacion]

## Validación de tests (sioma-tests)
[La sección de la Etapa 8; omitir en SDD-investigacion]

## Revisiones
[Completo: enlaces a los logs de `docs/logs/`. Liviano: resumen de
ponytail, `/code-review` y `/ponytail-debt` (hallazgos y qué se hizo)]

## Aprendizajes
Qué aprendí sobre SDD:
Qué aprendí sobre la tecnología:
Qué haría distinto la próxima vez:
```

Genera `docs/testings/PRUEBAS-MANUALES-<id>.md` con este formato:

```markdown
# Pruebas Manuales — [nombre del proyecto/trabajo]

## Prerrequisitos
- [Qué debe estar corriendo/instalado antes de probar — ej: Ollama
  con el modelo descargado, la base de datos con datos de seed, etc.]

## Paso 1: [nombre del caso a probar]
Comando:
\`\`\`bash
[comando exacto]
\`\`\`
Resultado esperado: [qué deberías ver]
Resultado obtenido: [ ] ✅ Coincide  [ ] ❌ No coincide — anota qué pasó

## Paso 2: [siguiente caso]
...

## Casos límite a verificar a mano
- [Cualquier caso que dependía de un mock en los tests automáticos —
  ej: "el LLM realmente genera SQL válido para preguntas ambiguas",
  "el sistema responde razonable con una pregunta rara"]
```

Identifica específicamente qué quedó mockeado o no cubierto en los
tests automáticos (Etapa 6) y conviértelo en un paso manual aquí — no
generes pasos genéricos, sino los que realmente hacen falta para
este trabajo en particular.

Adapta el contenido según el tipo:

- **SDD-agregar / SDD-refactor**: al menos un recorrido del camino
  feliz completo (end-to-end), tal como lo usaría un usuario real.
- **SDD-bug**: reproducir el bug ORIGINAL a mano (con los pasos exactos
  de la spec) y confirmar que ya no ocurre.
- **SDD-migracion**: pasos para verificar los datos migrados a mano
  (una consulta de solo lectura, nunca de escritura — respeta las
  prohibiciones de la sección de guardrails) antes de considerar la
  migración exitosa en el entorno real.
- **SDD-optimizacion**: pasos para reproducir la medición de rendimiento
  de forma manual, para que el usuario vea el número con sus propios ojos.
- **SDD-tests**: no aplica — los tests nuevos SON la prueba manual
  convertida en automática.
- **SDD-revision**: reproduce a mano el hallazgo original del revisor y
  confirma que ya no ocurre. Si el comentario se resolvió solo con tests,
  no aplica.
- **SDD-investigacion**: no aplica.

## Checklist resumen (etapas aplicables según el tipo)

- [ ] 0. Requisitos revisados (plugins sioma y ponytail, gh) y aprendizajes del proyecto anterior (si existen)
- [ ] 1. Spec completa y aprobada (plantilla correcta según el tipo), con su nivel: liviano o completo
- [ ] 2. Arquitectura/enfoque definido, sin sobreingeniería
- [ ] 3. Plan propuesto, sin implementar todavía
- [ ] 4. Aprobación explícita del usuario
- [ ] 5. Implementación limitada a lo aprobado (guardrail de alcance respetado)
- [ ] 6. Tests/mediciones según corresponda al tipo; `trace_ac.py` sale con 0 (cada AC con su test); en SDD-bug, salida en rojo del test antes del arreglo
- [ ] 7. Todo pasa, verificado que no se debilitó ningún test
- [ ] 8. Tests validados con la skill `sioma:tests` (o `sioma-tests` si no está el plugin; auditoría + mutación), resultado anotado para el cierre (salvo SDD-investigacion)
- [ ] 9. Ponytail (complejidad) + `/code-review` (bugs) corridos según el tipo, en paralelo con la auditoría de la Etapa 8 (subagentes de solo lectura) — ponytail logueado en español, code-review con su propio reporte, ambos en `docs/logs/` (en nivel liviano, resumidos en el CIERRE)
- [ ] 10. Documentación (README o documento de hallazgos) generada y pasa la prueba de fuego, más docs/prs/PR-<id>.md generado (salvo SDD-investigacion); si el trabajo tocó endpoints HTTP, Swagger revisado y sin schemas opacos; si cambió un contrato que consume el front/mobile, entrega al front generada (página compartible o `docs/prs/ENTREGA-FRONT-<id>.md`) con su link en el PR y en el CIERRE
- [ ] 11. Checkpoint con aprendizajes documentado, incluye `/ponytail-debt` corrido (salvo SDD-investigacion)
- [ ] Paso final (solo nivel completo). docs/testings/PRUEBAS-MANUALES-<id>.md generado (no bloquea el cierre, es para verificar con calma después)
