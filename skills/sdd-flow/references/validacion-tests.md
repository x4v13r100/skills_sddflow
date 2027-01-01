# Etapa 8: qué audita sioma-tests y verificación por mutación

Referencia de `SKILL.md` (sdd-flow). Las prohibiciones de `SKILL.md` aplican siempre.

## Qué debe cubrir la auditoría

Que la revisión cubra, como mínimo: nombre con la regla de negocio,
   Arrange/Act/Assert con un comportamiento por test, cobertura
   positivo/negativo/frontera/destructivo (lo que no aplique va a
   «sin cubrir», no se rellena), declaración de contra qué corre el
   test (mock/memoria/BD real) y antipatrones (tests cáscara,
   integración mockeada mal nombrada, tests deshabilitados).
## Verificación por mutación

**Verificación por mutación** de los tests que protegen un criterio
   de aceptación: rompe el comportamiento y confirma que el test se
   pone rojo. Procedimiento seguro (funciona aunque el archivo tenga
   cambios sin commitear, que es lo normal en esta etapa):
   1. Copia el archivo a un temporal fuera del repo (el directorio
      scratch/temporal de la sesión), **nunca** uses
      `git checkout -- <archivo>` ni `git stash` para restaurar: borrarías
      la implementación sin commitear.
   2. Aplica la mutación, corre el test y anota si se puso rojo.
   3. Restaura copiando el temporal sobre el archivo y confirma que son
      idénticos (`cmp <temporal> <archivo>` sin salida). Si no coinciden,
      detente y avisa antes de hacer nada más.
   Una mutación a la vez, y restaura antes de la siguiente.

## Sección para el CIERRE

Guarda el resultado: se incluye en `docs/closed/CIERRE-PROYECTO-<id>.md`
   (Etapa 11) con esta sección:

```markdown
## Validación de tests (sioma-tests)
Tests revisados: [archivos]
Hallazgos y correcciones: [lista o "ninguno"]
Mutaciones probadas: [qué se rompió → qué test falló]
Sin cubrir (y por qué): [lista o "nada"]
```
