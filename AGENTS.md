# AGENTS.md

Instrucciones para OpenCode al trabajar en este proyecto.

## Propósito del proyecto

Implementar la multiplicación de matrices `mimatmul(A, B)` en Python puro,
medir su rendimiento con un benchmark y comparar contra una implementación de
referencia. El proyecto también recopila información del computador en
`data/system_info.json`.

## Reglas de trabajo

- Mantener el código sencillo y legible.
- No inventar mediciones ni resultados: todo dato reportado debe salir de
  ejecuciones reales del código.
- No ejecutar comandos destructivos de Git (por ejemplo, `git reset --hard`,
  `git push --force`, `git clean`).
- No subir credenciales ni secretos al repositorio.
- Ejecutar las pruebas después de modificar código:

```powershell
python -m pytest tests
```

- La función principal vive en `src/mimatmul.py` con la firma `mimatmul(A, B)`.
- Las pruebas van en `tests/`.
