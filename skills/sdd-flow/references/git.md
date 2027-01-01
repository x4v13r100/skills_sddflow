# Convenciones de Git y GitHub: resumen de respaldo

Referencia de `SKILL.md` (sdd-flow). Las prohibiciones de `SKILL.md` aplican siempre.

**Ramas**
- Formato: `tipo/<id-del-ticket>/descripcion-corta`
  (ej. `fix/86bcx9h4p/timeout-llamadas-noti`). Sin ticket:
  `tipo/descripcion-corta`.
- Tipos válidos: `feat`, `fix`, `refactor`, `perf`, `test`, `docs`,
  `chore`, `hotfix`. Nunca `feature`, `bug` ni `add`.
- Descripción en kebab-case, minúsculas, sin tildes.
- Sin nombres de personas en la rama.

**Commits**
- Formato: `tipo(ámbito): descripción` — ámbito opcional
  (ej. `fix(mapa): borde completo en las cards seleccionadas`).
- En español, en presente, primera línea ≤ 72 caracteres.
- El cuerpo explica el porqué cuando no es evidente; el qué ya está en
  el diff.
- Un commit, un cambio. Nada de `fix: calculo palma 2`.
- Si Claude Code escribió el cambio, se conserva la línea de coautoría.

**Pull requests**
- Título con el mismo formato que un commit. Nunca el nombre de la rama.
- Un PR por ticket. Si el ticket toca varios repos: un PR por repo, con
  el mismo id.
- Destino `master`, salvo en repos que usen `desarrollo` como paso previo.
- Descripción con las secciones de la plantilla de la Etapa 10
  (Resumen, Ticket, Cambios, Cómo se probó, Impacto y riesgos, Evidencia).

**Revisión e integración**
- Una aprobación de otra persona del equipo (distinta del autor) antes de
  integrar a `master`.
- Integra el autor, después de la aprobación y con las pruebas en verde.
- Merge commit (no squash, no rebase). La rama se borra al integrar.
- `hotfix` puede integrarse sin esperar aprobación, pero lleva PR y se
  revisa después.
- `master` protegida: sin push directo ni force-push.

**Al preparar el commit**
- Revisa el diff que va a entrar: nada ajeno al cambio, generado ni con
  secretos.
- Nunca te saltes los hooks del repo (`--no-verify`).

**Excepción:** `sioma_ops` usa el formato de ramas, pero conserva por
ahora su estilo de commits (`Área: descripción`).
