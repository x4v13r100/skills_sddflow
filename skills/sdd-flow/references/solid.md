# Principios SOLID (guía de diseño de la Etapa 5)

Referencia de `SKILL.md` (sdd-flow). Las prohibiciones de `SKILL.md` aplican siempre.

### Principios SOLID (guía de diseño, no checklist burocrático)

Al escribir o tocar clases/funciones en esta etapa, estos 5 principios
evitan el tipo de deuda que un refactor tiene que deshacer después.
Aplícalos con criterio — son una guía para decidir, no una lista de
casillas a marcar por archivo:

- **S — Responsabilidad única**: si una clase/función cambia por más de
  una razón de negocio distinta, está mezclando responsabilidades. Señal
  de alarma: un método que valida, calcula y persiste en el mismo bloque.
- **O — Abierto/cerrado**: agregar un caso nuevo (un tipo de regla, un
  estado nuevo) no debería obligar a reescribir un `if/elif` gigante ya
  existente en cada lugar que lo usa — pero no inventes una jerarquía de
  clases "por si acaso". Aplica esto solo cuando la spec ya trae un
  segundo caso real, no uno hipotético (ver YAGNI de ponytail).
- **L — Sustitución de Liskov**: si una función acepta un tipo base (o una
  interfaz implícita en Python — un objeto con ciertos métodos),
  cualquier implementación debe poder usarse sin romper al llamador.
  Señal de alarma: un `isinstance()` o `if tipo == X` dentro de una
  función que debería tratar a todas sus entradas igual.
- **I — Segregación de interfaces**: no fuerces a un caller a depender de
  métodos que no usa. Señal de alarma: una clase con muchos métodos
  públicos donde cada caller solo usa dos o tres — partirla por uso real,
  no por anticipación.
- **D — Inversión de dependencias**: el código de negocio (service) no
  debería depender directamente de detalles de infraestructura (una
  librería HTTP concreta, el motor de BD exacto), sino de una abstracción
  que el detalle implementa. Sigue la separación de capas que el repo ya
  usa (ej. un service que no arma SQL ni sabe qué motor hay debajo); no
  inventes una capa nueva para cumplir este principio.

**Cuándo priorizarlos sobre el guardrail de alcance:** si aplicar SOLID
implicaría tocar algo fuera del plan aprobado (ej. partir una clase ya
existente que no está en el alcance), no lo hagas en silencio — repórtalo
como hallazgo para la Etapa 9 (`/code-review` o `/ponytail-review`), no lo
mezcles con la implementación de esta etapa.

**No es un passthrough para sobreingeniería:** Abierto/Cerrado y
Segregación de interfaces son los dos que más fácil se usan para
justificar abstracciones que la spec no pidió. Si ponytail
(`/ponytail-review`) y SOLID chocan en una decisión puntual, gana ponytail
salvo que haya un segundo caso real y actual (no hipotético) que SOLID
resuelve y YAGNI no.
