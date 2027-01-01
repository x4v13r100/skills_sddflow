# Etapa 10: Swagger, entrega al front y descripción del PR

Referencia de `SKILL.md` (sdd-flow). Las prohibiciones de `SKILL.md` aplican siempre.

### Swagger / documentación de rutas (si el trabajo agrega o modifica endpoints HTTP)

Cada endpoint nuevo o modificado debe quedar documentado en el propio
código para que su documentación (Swagger/OpenAPI) lo muestre completo — la
idea es poder entregárselo "masticado" a quien consuma la API
(mobile/frontend), sin que tengan que leer el código ni preguntarte qué
significa cada campo.

Lo de abajo es para FastAPI + Pydantic. En otro stack aplica lo mismo con
su herramienta (decoradores o anotaciones OpenAPI, JSDoc, etc.); si el repo
no genera documentación de rutas, dilo en una línea en el cierre y no
montes una herramienta nueva para esto:
- `summary` y `description` en el decorador de la ruta: qué hace,
  cuándo devuelve error, qué regla de negocio aplica.
- `responses={...}` con los códigos de error relevantes, explicados.
- Cada campo de los schemas Pydantic de entrada/salida con
  `Field(description=...)`. **Nunca** un `Dict[str, Any]` (u objeto
  igual de opaco) para una respuesta con forma conocida — si de verdad
  es dinámico (ej. un mapa `{id_local: id_real}`), documéntalo en la
  descripción de la ruta, ya que el schema no puede.

Antes de dar por cerrada esta etapa, revisa `app.openapi()` (o abre
`/docs`) y confirma que ningún endpoint tocado en este trabajo tiene un
schema de respuesta opaco (`additionalProperties: true` sin ningún
campo declarado) — si lo tiene, no está listo para entregarle a otro
equipo, aunque los tests pasen.

### Entrega al front (si el trabajo cambia un contrato que consume el front o mobile)

Al terminar una spec que agrega o cambia endpoints HTTP, campos de
request/response, códigos de error o una regla de negocio que se ve en
pantalla, genera además un documento de contrato listo para entregar al
equipo de front/mobile. Swagger describe cada endpoint por separado; esta
entrega explica la feature completa y qué tiene que hacer la pantalla.
Aplica a `SDD-agregar`, y a `SDD-bug` / `SDD-refactor` solo si cambia lo que
el front envía o recibe. Si no hay contrato nuevo, no se genera (dilo en una
línea en el cierre, no lo omitas en silencio). No esperes aprobación para
generarlo, pero el usuario lo revisa antes de compartirlo.

**Formato:** una página publicada con la herramienta Artifact (privada por
defecto: avisa al usuario que debe compartirla desde el menú Share para que
el front pueda abrirla). Si el usuario prefiere un archivo, un `.md` en
`docs/prs/ENTREGA-FRONT-<id>.md`. Se escribe para quien no vio la conversación y
no usa nombres de funciones internas.

**Contenido mínimo (en este orden):**
1. Qué cambia y qué NO cambia (compatibilidad con lo que el front ya envía
   y lee hoy), más una tabla de endpoints: método, ruta, autenticación y
   código de éxito.
2. Qué enviar: un JSON de ejemplo copiable por cada caso (el de siempre y el
   nuevo), con las reglas de cada campo.
3. Qué devuelve: un ejemplo de la respuesta real con su forma exacta
   (nulls, números como decimales). Verifícalo contra el schema o contra un
   test, no de memoria.
4. Errores: el formato de la respuesta y una tabla código → cuándo ocurre →
   qué hace el front. Usa los textos reales del código, y aclara si el
   backend devuelve solo el primer error.
5. Lo que el front debe impedir en pantalla para no llegar a un 400/422,
   como lista de verificación.
6. Si hay un cálculo visible (simulador, previsualización, totales): tabla
   de ejemplos numéricos y una función de referencia para copiar.
7. Después de guardar y compatibilidad con datos viejos: qué hay que
   reprocesar o refrescar, cómo se leen los registros anteriores a la
   feature.
8. Orden de despliegue entre repos y qué pasa si el front sale antes.

**Verificación:** cada ejemplo, código de error y mensaje del documento debe
coincidir con lo que hace el código y con un test de la Etapa 6. Un ejemplo
inventado en una entrega al front es un bug que otro equipo va a descubrir
tarde.

Deja el link (o la ruta del archivo) en "Evidencia" del PR y en
el `CIERRE`.

### Descripción del PR (`docs/prs/PR-<id>.md`)

Al cerrar cualquier tipo de trabajo (salvo `SDD-investigacion` y
`SDD-revision`), genera
además un archivo `docs/prs/PR-<id>.md` con la descripción lista para copiar
a un pull request real (GitHub, GitLab, Azure DevOps, etc.):

El título del PR va en formato de commit (`tipo(ámbito): descripción`,
≤ 72 caracteres, en español), nunca el nombre de la rama. Las secciones
Resumen, Ticket, Cambios y Cómo se probó son obligatorias; Impacto y
riesgos y Evidencia, si aplican (si no aplican, escribe "No aplica", no
las borres en silencio).

```markdown
<!-- Título del PR: tipo(ámbito): descripción -->
<!-- Rama: tipo/<id-ticket>/descripcion-corta → master -->

## 📋 Resumen
[2-3 frases: qué cambia y por qué. Referencia a `docs/specs/SPEC-<id>.md`]

## 🎫 Ticket
[Link al ticket de ClickUp, o "Sin ticket"]

## 📝 Cambios
| Archivo | Qué cambió |
|---|---|
| `archivo.py` | [descripción corta] |

## 🧭 Cómo se probó
```bash
[comandos exactos que se ejecutaron]
```
- Resultado: [N/N tests ✅; qué cubren los nuevos (acceptance criteria)]
- Revisiones: `/ponytail-review` y `/code-review` sin hallazgos
  pendientes — logs en `docs/logs/` (en nivel liviano, resumen en el CIERRE)
- **No se probó:** [lo que quedó sin cubrir y por qué, o "nada"]

## ⚠️ Impacto y riesgos
- A quién afecta: [módulos, pantallas, otros repos]
- Migraciones: [sí/no y cuáles]
- Cómo revertir: [revert del merge commit, rollback de migración, etc.]

## 📸 Evidencia
[Capturas, salidas, diagrama del flujo de la Etapa 2 (mermaid o ASCII),
link a la entrega al front si existe]

## ☑️ Checklist antes de integrar
- [ ] Título en formato `tipo(ámbito): descripción`, no el nombre de la rama
- [ ] Spec aprobada y acceptance criteria cumplidos
- [ ] Sin código fuera del alcance declarado
- [ ] Documentación (README) actualizada
- [ ] Aprobación de otra persona del equipo (salvo `hotfix`)
- [ ] Pruebas en verde; se integra con merge commit y se borra la rama
```

Adapta las secciones según el tipo de trabajo:

- **SDD-bug**: agrega una sección "Cómo reproducir el bug (antes del fix)"
  con los pasos exactos, para que el revisor pueda confirmarlo.
- **SDD-migracion**: agrega la sección "Plan de rollback" completa
  (copiada de la spec), porque en un PR de migración el revisor necesita
  verla sin tener que ir a buscar la spec aparte.
- **SDD-optimizacion**: agrega una tabla "Antes / Después" con las
  métricas medidas (no solo decir "ahora es más rápido").
- **SDD-refactor**: agrega el resultado de `/ponytail-gain` (líneas/
  complejidad ahorrada) como evidencia concreta del beneficio.
