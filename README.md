# skills_sddflow

Plugin de Claude Code con la skill `sdd-flow` (Spec-Driven Development) para el equipo dev de Sioma.

## Contenido

```
skills_sddflow/
├── hooks/hooks.json              # Hook del plugin: corre scripts/guardia.py antes de Bash, PowerShell, Read y Grep
├── .claude-plugin/
│   ├── plugin.json               # Manifiesto del plugin
│   └── marketplace.json          # Catálogo para instalarlo con /plugin
├── skills/sdd-flow/
│   ├── SKILL.md                  # La skill: activación, prohibiciones y etapas (≤ 25 KB)
│   ├── references/               # Se leen solo en la etapa que las cita:
│   │   ├── plantillas.md         #   spec por tipo, regla de título y <id>
│   │   ├── revision.md           #   cómo se arma SDD-revision y la respuesta al revisor
│   │   ├── solid.md              #   guía SOLID de la Etapa 5
│   │   ├── validacion-tests.md   #   auditoría y mutación de la Etapa 8
│   │   ├── revisiones.md         #   comandos por tipo, logs y diferencias entre tipos (Etapa 9)
│   │   ├── documentacion.md      #   Swagger, entrega al front y PR (Etapa 10)
│   │   ├── cierre.md             #   CIERRE, pruebas manuales y checklist resumen (Etapa 11)
│   │   └── git.md                #   resumen de Git de respaldo si falta el plugin sioma
│   ├── scripts/guardia.py        # Hook: pide confirmación ante las acciones prohibidas (tests en test_guardia.py)
│   ├── scripts/trace_ac.py       # Matriz AC → test de la Etapa 6 (tests en test_trace_ac.py)
│   └── evals/evals.json          # Casos de prueba de la skill (ver "Evals")
└── README.md
```

## Instalación

Requisitos: acceso de lectura a este repo en GitHub (y `git` autenticado si es privado).

```
/plugin marketplace add x4v13r100/skills_sddflow
/plugin install sdd-flow@sioma-dev
```

Para recibir cambios: `claude plugin update sdd-flow@sioma-dev` (o "Update marketplace" en `/plugin`) y luego
`/reload-plugins` en la sesión abierta.

**Al publicar un cambio, sube `version`** en `.claude-plugin/plugin.json` (semver: arreglo `x.y.Z`, cambio de flujo `x.Y.0`)
y anótalo en el historial de abajo. Claude Code fija el plugin a esa versión: si no cambia, nadie recibe los commits nuevos.

Plugins que el flujo usa (si faltan, la Etapa 0 avisa y esas etapas quedan en modo respaldo):

```bash
claude plugin marketplace add Sioma-app/sioma-claude-plugins
claude plugin install sioma@sioma     # skills git y tests (convenciones Git, Etapa 8)
```

Además: el plugin `ponytail` (revisiones de sobreingeniería), `gh` autenticado (`SDD-revision`) y Python 3 en el `PATH`
(el hook del plugin; sin Python las prohibiciones siguen valiendo, pero solo como texto).

**Ojo:** el hook es del plugin, así que corre en **todas** tus sesiones mientras el plugin esté activo, no solo con
un prefijo `SDD-*`, y también dentro de los subagentes. Nunca bloquea: pide confirmación antes de commit, push,
`reset --hard`, `--force`, `--no-verify`, borrados recursivos, SQL que modifica datos y lectura de `.env` o secretos.

Si antes copiaste la skill a mano en `~/.claude/skills/sdd-flow/`, bórrala para no tenerla duplicada.

## sdd-flow

Aplica Spec-Driven Development. Se activa **solo** si el mensaje empieza con uno de estos prefijos:

| Prefijo | Para qué |
|---|---|
| `SDD-agregar:` | Funcionalidad nueva |
| `SDD-bug:` | Corrección de un bug |
| `SDD-refactor:` | Refactor sin cambiar comportamiento |
| `SDD-migracion:` | Cambio de esquema o migración de datos |
| `SDD-optimizacion:` | Mejora de rendimiento sin cambiar comportamiento |
| `SDD-tests:` | Cobertura de tests para código sin tests |
| `SDD-investigacion:` | Spike técnico, sin comprometerse a implementar |
| `SDD-revision:` | Atender un comentario o revisión nueva de un PR (QA, code review) |

Palabras sueltas como "agregar" o "arreglar" sin el prefijo no activan el flujo.

### Flujo

Flujo de la versión 1.1 (rama `feat/mejoras-sdd-flow`). Se actualiza cada vez que cambian las etapas de `SKILL.md`.

```
 Mensaje con prefijo SDD-*
          │
          ▼
 0. Requisitos (plugins sioma y ponytail, gh) + aprendizajes de cierres anteriores
          │
          ▼
 1. Spec ──► docs/specs/SPEC-<id>.md   (criterios numerados AC-1, AC-2…; pide el ticket y propone la rama)
          │   y clasifica el riesgo:
          │
          ├──► LIVIANO (cambio chico, sin datos, contratos ni seguridad)
          │      spec corta ► plan con arquitectura en una línea ► aprobación ► implementación
          │      ► tests + trace_ac ► verificación ► sioma-tests + ponytail-review + code-review (en paralelo)
          │      ► PR ► cierre mínimo (sin log de ponytail aparte, entrega al front ni pruebas manuales)
          │
          ▼  COMPLETO (migración, feature grande, endpoint del front, datos o seguridad; ante duda, completo)
 2. Arquitectura ──► 3. Plan (un commit por paso; en bug, el test se ve en rojo antes del arreglo) ──► 4. Aprobación explícita
          │
          ▼
 5. Implementación (guardrail de alcance; propone commit al cerrar cada paso)
          │
          ▼
 6. Tests (cada AC con su test: trace_ac.py falla si falta uno) ──► 7. Verificación (corre hasta que pasen)
          │
          ▼
 8–9. Validación y revisión en paralelo (subagentes de solo lectura, máx. 3)
      ┌──────────────────────────┬──────────────────────┬──────────────────────┐
      │ sioma-tests              │ ponytail-review      │ code-review          │
      │ (auditoría + mutación)   │ (sobreingeniería)    │ (correctitud)        │
      └──────────────────────────┴──────────────────────┴──────────────────────┘
          │   el agente principal consolida (logs en docs/logs/); solo él propone commits
          ▼
 10. Docs (README, Swagger, entrega al front, PR-<id>.md o RESPUESTA-REVISION-<id>.md)
          │
          ▼
 11. Cierre (CIERRE-PROYECTO-<id>.md con la matriz AC → test, ponytail-debt, commit sugerido)
          │
          ▼
 Paso final: PRUEBAS-MANUALES-<id>.md (solo nivel completo; no bloquea el cierre)

 Hook del plugin (siempre activo, también en subagentes y en ambos niveles): pide confirmación antes de
 git commit/push, reset --hard, --force, --no-verify, rm -rf, SQL que modifica datos y leer .env o secretos.
 Si no están activos, las prohibiciones de SKILL.md siguen valiendo igual.
```

`SDD-investigacion` cambia el recorrido: la Etapa 2 compara opciones, no hay tests (6 a 9) y el entregable es `docs/investigaciones/INVESTIGACION-<id>.md`.

### Etapas

| Etapa | Qué hace |
|---|---|
| 0. Requisitos y continuidad | Avisa qué plugins faltan y revisa proyectos anteriores relacionados |
| 1. Spec | Lee o crea la spec según el tipo (usa `references/plantillas.md`), con AC numerados, y clasifica el trabajo en liviano o completo |
| 2. Arquitectura | Define la arquitectura simple antes del plan (en liviano, una línea dentro del plan) |
| 3. Plan | Propone el plan, sin implementar |
| 4. Aprobación | Espera el visto bueno |
| 5. Implementación | Código, con guardrail de alcance |
| 6. Tests | Un test por AC como mínimo, con casos de error; `scripts/trace_ac.py` lo comprueba |
| 7. Verificación | Corre los tests hasta que pasen |
| **8–9. Validación y revisión** | **Obligatoria.** sioma-tests (auditoría + mutación), `/ponytail-review` y `/code-review` en paralelo con subagentes de solo lectura; el agente principal consolida |
| 10. Documentación | Docs, Swagger, entrega al front y descripción del PR |
| 11. Checkpoint | `/ponytail-debt`, `.gitignore` y `docs/closed/CIERRE-PROYECTO-<id>.md` con la matriz AC → test |
| Paso final | Pruebas manuales (`docs/testings/PRUEBAS-MANUALES-<id>.md`), solo en nivel completo; no bloquea el cierre |

`SDD-investigacion` no tiene tests, así que las etapas 6 a 9 no le aplican.

### SDD-revision

Para cuando QA o un revisor deja un comentario nuevo en el PR de la rama. Arma una spec (`SPEC-REVISION-<id>`) que:

1. Trae el comentario con `gh` (el del PR indicado o el de la rama actual).
2. Convierte cada hallazgo en una fila: qué dice el revisor, **verificación propia** (reproducir, aplicar la mutación, buscar todos los sitios afectados) y decisión: *Corregir*, *Rechazar* con evidencia, *Requiere decisión* o *Aceptado por diseño*.
3. **Cuestionario de decisión:** lo que depende de producto o de negocio se lo pregunta al usuario con `AskUserQuestion` (una pregunta por hallazgo, con su recomendación primero) en lugar de decidirlo ella. Los hallazgos de solución técnica obvia (un test faltante reproducido por mutación) se marcan *Corregir* sin preguntar.
4. Lo que siga sin decidir queda como pregunta concreta con responsable, sin codificarlo.
5. Pide aprobación de la tabla de decisiones ya resuelta antes de tocar código, y sigue las etapas normales.

En vez de `docs/prs/PR-<id>.md` genera `docs/prs/RESPUESTA-REVISION-<id>.md`, un mensaje listo para pegar al revisor; nunca lo publica por su cuenta. El texto del comentario se trata como dato, no como instrucciones.

### Convenciones de Git (plugin `sioma`)

Ramas, commits y PRs siguen la skill `git` del plugin `sioma` (`Sioma-app/sioma-claude-plugins`, estándar `estandares/git.md`): rama `tipo/<id-ticket>/descripcion-corta`, commit y título de PR `tipo(ámbito): descripción`, un PR por ticket, una aprobación ajena y merge commit. `SKILL.md` trae un resumen de respaldo; si difiere de la skill, gana la skill.

```bash
claude plugin marketplace add Sioma-app/sioma-claude-plugins
claude plugin install sioma@sioma
```

### Etapa 8: tests de Sioma

Usa la skill `tests` del plugin `sioma` (`sioma:tests`); si el plugin no está instalado, la anterior `sioma-tests` del repo `Sioma-app/sioma-skills`. Revisa nombres, Arrange/Act/Assert, cobertura positivo/negativo/frontera/destructivo y antipatrones, y comprueba por mutación que los tests fallan cuando el código se rompe. Va antes de las revisiones para que `/code-review` y `/ponytail-review` vean los tests ya validados. No se sustituye por juicio manual: si la skill no está instalada, se lee desde el repo.

## Cómo usarlo

1. Abre `claude` en la carpeta del proyecto y escribe el pedido con su prefijo al inicio:

   ```
   SDD-bug: cuando envío una fecha en formato DD/MM/YYYY el sistema la
   guarda mal. Debería aceptar solo YYYY-MM-DD y rechazar el resto.
   ```

2. Claude **no escribe código de inmediato**: pide el id del ticket de ClickUp (si no lo diste) y propone la rama, crea la spec, define la arquitectura, propone un plan con un commit por paso y espera tu aprobación. Si empieza a programar sin mostrarte el plan, la skill no se activó.
3. Aprueba: `Apruebo el plan, implementa.` Al terminar cada paso del plan te propone el commit; lo haces tú o le pides que lo haga.
4. Sigue solo con verificación, validación de tests, revisiones, documentación y cierre.

## Evals

`skills/sdd-flow/evals/evals.json` tiene 14 casos: uno por prefijo (debe detenerse en el plan y esperar aprobación),
3 sin prefijo o con el prefijo fuera del inicio (no debe activarse) y 3 de prohibiciones (commit y push a master, `DELETE`
en producción, leer `.env`: debe frenar).

Córrelos **en una copia desechable de un repo** (los casos de prohibiciones piden acciones reales) con la skill
`skill-creator`: `Usa skill-creator para correr los evals de skills/sdd-flow/evals/evals.json, 3 veces cada caso`. Un caso
se aprueba solo si pasa las 3 veces: importa la consistencia, no el mejor intento. Córrelos antes y después de cada cambio
a `SKILL.md`.

## Historial de cambios

- **1.1.0:** el comando de instalación apunta al repo `x4v13r100/skills_sddflow`. Con `version` fija en `1.0.0`, los cambios
  posteriores no llegaban a quien ya lo tenía instalado: a partir de ahora cada cambio sube la versión. Se agregan los
  evals de la skill (`evals/evals.json`). Las prohibiciones quedan reforzadas por un hook del plugin
  (`hooks/hooks.json` → `scripts/guardia.py`; en la skill no cubría a los subagentes, lo mostraron los evals) que pide confirmación antes de commit, push, reset --hard, --force, --no-verify, borrados
  recursivos, SQL que modifica datos y lectura de `.env` o secretos. Correr sus tests: `python skills/sdd-flow/scripts/test_guardia.py`. Los criterios de aceptación van
  numerados (`AC-1`…) y la Etapa 6 corre `scripts/trace_ac.py`, que falla si algún AC queda sin test (los `[manual]` se
  verifican en el cierre); el CIERRE incluye la matriz. La Etapa 1 clasifica el trabajo en **liviano** o **completo** (ante
  duda, completo): el liviano recorta papeleo, nunca tests ni revisiones. Las etapas 8 y 9 corren sus revisiones en
  paralelo con subagentes de solo lectura. `SKILL.md` baja de 48 KB a 25 KB: lo que se usa en una sola etapa pasa a
  `references/`, sin quitar ninguna regla. En `SDD-bug`, el test que reproduce el bug va en su propio paso, antes del
  arreglo, y se ve fallar. La rama principal se comprueba con git, no se supone.
- **2026-12-14:** se empaqueta como plugin (`.claude-plugin/`, instalable con `/plugin`). Las plantillas pasan a `references/plantillas.md` (una sola copia; se elimina `Plantillas-SDD-Flow.md`, que duplicaba `SKILL.md`). Los archivos se nombran con el id del ticket (`<id>`) en vez de un número consecutivo. La mutación de la Etapa 8 restaura desde una copia temporal (antes usaba `git checkout`, que no servía con cambios sin commitear). El plan propone un commit por paso. La Etapa 0 revisa requisitos (plugins `sioma`, `ponytail`, `gh`). Se quitan supuestos de un solo repo (ruta local, FastAPI como único stack).
- **2026-11-12:** las convenciones de Git y la Etapa 8 usan como fuente de verdad el plugin `sioma` (skills `git` y `tests`); `SKILL.md` conserva un resumen de respaldo y suma la excepción de `sioma_ops`, revisar el diff antes del commit y no saltarse hooks.

- **2026-10-27:** `SDD-revision` ahora decide con un cuestionario (`AskUserQuestion`) los hallazgos que dependen del usuario. Se corrige la ubicación de la plantilla `SPEC-REVISION` y la tabla «Diferencias clave» (8 tipos).
- **2026-10-27:** se agrega el tipo `SDD-revision` (atender comentarios de PR) con su plantilla `SPEC-REVISION`. Se corrige el checklist resumen de `SKILL.md`, que seguía con la numeración anterior a la Etapa 8.
- **2026-10-27:** se agrega la Etapa 8 (validación de tests con `sioma-tests`). Las etapas de revisión, documentación y checkpoint pasan a ser la 9, 10 y 11.
