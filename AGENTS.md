# AGENTS.md

Guía operativa del repositorio `antigravity-ui-design-system`.

## Resumen

Skill de sistema de diseño UX/UI de alto contraste (acento único Azul, modos `[data-theme="dark"]` y `[data-theme="light"]`), acompañada de 43 guías Markdown en `references/`, una colección local de íconos Material Symbols Outlined en `resources/icons/` y utilitarios Python sin dependencias externas en `scripts/`.

## Comandos de verificación

```bash
python3 scripts/validar-skill.py
python3 scripts/buscar-icono.py settings
```

No hay paso de build ni gestor de paquetes. Todos los scripts usan únicamente la biblioteca estándar de Python 3.

## Mapa del repositorio

- `SKILL.md`: punto de entrada, frontmatter YAML (`name`, `description`), índice de referencias, 4 contratos obligatorios, anti-patrones y checklist.
- `README.md`: presentación general, uso rápido de `buscar-icono.py`, instalación y enlace a contribución.
- `CONTRIBUTING.md`: flujo de PR, convenciones de commits y criterios de revisión.
- `references/guia-de-edicion.md`: arquitectura y reglas de mantenimiento.
- `references/01-fundamentos/colores-temas.md`: **única fuente de verdad** para `:root`, `[data-theme="dark"]` y `[data-theme="light"]`.
- `references/01-fundamentos/` a `07-calidad-normas/`: guías por categoría.
- `resources/icons/material-symbols-outlined/`: `3,949` SVG canónicos.
- `resources/icons/legacy-extra/`: `30` SVG legacy con glifo único.
- `resources/icons/material-symbols-outlined-index.json`: índice JSON consultado por `scripts/buscar-icono.py`.
- `scripts/buscar-icono.py`: buscador CLI de íconos.
- `scripts/validar-skill.py`: validador de integridad del repositorio.

## Reglas obligatorias

1. **No redefinas `:root {`** fuera de `references/01-fundamentos/colores-temas.md` (única excepción permitida: `@media print` en `references/07-calidad-normas/impresion-exportacion.md`).
2. **Acento único Azul**: no agregues otro acento interactivo. Reserva `success`, `danger`, `warning`, `info`, `purple` y `neutral` para estados semánticos.
3. **Paridad de temas**: todo token, ejemplo o componente nuevo debe contemplar `[data-theme="dark"]` y `[data-theme="light"]` con contraste AA/AAA.
4. **Respeta los 4 contratos de `SKILL.md`**: cabecera de sidebar, botón de colapso (`collapse toggle / menu fold`), encabezados de sección en mayúsculas y selector de tema de 3 íconos (`Sistema | Claro | Oscuro`).
5. **Enlaces relativos válidos**: usa rutas `./` o `../` verificables y actualiza `SKILL.md`, `references/guia-de-edicion.md` y `README.md` si agregas, mueves o eliminas guías.
6. **Límite de tamaño**: mantén cada `.md` de documentación y guías en `<= 500` líneas.
7. **Idioma**: escribe documentación, comentarios y mensajes en español, siguiendo `references/01-fundamentos/voz-microcopy.md`.
8. **Íconos y SVGs**: no modifiques archivos SVG ni `material-symbols-outlined-index.json` de forma aislada; el conteo de entradas del índice debe coincidir exactamente con los archivos en disco.
9. **Sin dependencias externas**: no agregues `requirements.txt`, `package.json` ni librerías de terceros para scripts de mantenimiento.

## Alcance de cambios

- Haz cambios mínimos y directos al objetivo solicitado.
- No reformatees archivos que no necesitas modificar.
- No dejes archivos temporales, cachés (`__pycache__/`) ni cambios sin verificar.

## Criterio de finalización

Antes de cerrar cualquier cambio:

1. Ejecuta `python3 scripts/validar-skill.py` y confirma código de salida `0`.
2. Si modificaste `scripts/buscar-icono.py` o `resources/icons/`, ejecuta `python3 scripts/buscar-icono.py settings`.
3. Revisa `git diff` y `git status` para confirmar que no hay cambios no deseados.
