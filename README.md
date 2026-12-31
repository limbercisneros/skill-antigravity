# antigravity-ui-design-system

> **Estado:** Pre-alpha (`v0.1.0-pre-alpha`)

Skill de sistema de diseño UX/UI unificado de alto contraste (Strong) inspirado en Google Antigravity Desktop, con modo oscuro (`[data-theme="dark"]`) y modo claro (`[data-theme="light"]`), acento único Azul y colores semánticos dedicados para cada estado.

## Contenido

- [`SKILL.md`](./SKILL.md) — Instrucciones principales, flujo de ejecución, reglas obligatorias de navegación/tema, anti-patrones y checklist.
- `references/` — 43 documentos Markdown organizados en 7 categorías (`01-fundamentos` a `07-calidad-normas`), más `pastilla-deslizante.md` y `guia-de-edicion.md`.
- `resources/icons/` — Colección local de íconos Material Symbols Outlined (`3,949` SVG canónicos, `30` extras legacy, índice JSON y catálogo por categorías en `catalogo/`).
- [`scripts/buscar-icono.py`](./scripts/buscar-icono.py) — Buscador CLI para la colección local de íconos.

## Uso rápido del buscador de íconos

```bash
python scripts/buscar-icono.py settings
python scripts/buscar-icono.py tema --cat "UI actions"
python scripts/buscar-icono.py menu_open --svg
python scripts/buscar-icono.py dark_mode --copy ./public/icons/
```

## Instalación

Clona este repositorio en tu carpeta de skills de Antigravity:

```bash
git clone https://github.com/limbercisneros/skill-antigravity.git ~/.gemini/config/skills/antigravity-ui-design-system
```

En Windows (PowerShell):

```powershell
git clone https://github.com/limbercisneros/skill-antigravity.git "$env:USERPROFILE\.gemini\config\skills\antigravity-ui-design-system"
```

## Notas de pre-alpha

Esta es la primera publicación en estado **pre-alpha**. La estructura, los tokens y las guías pueden cambiar antes de una versión estable.

## Licencia

[MIT](./LICENSE) — Copyright (c) 2026 LimberCisneros.
