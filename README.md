# antigravity-ui-design-system

Skill de sistema de diseño UX/UI unificado de alto contraste (Strong) inspirado en Google Antigravity Desktop, acento único Azul y colores semánticos dedicados para cada estado.

## Contenido

- [`SKILL.md`](./SKILL.md) — Instrucciones principales, flujo de ejecución, reglas obligatorias de navegación/tema, anti-patrones y checklist.
- `references/` — 43 documentos Markdown organizados en 7 categorías.
- `resources/icons/` — Colección local de íconos Material Symbols Outlined.
- [`scripts/buscar-icono.py`](./scripts/buscar-icono.py) — Buscador CLI para la colección local de íconos.

## Uso rápido del buscador de íconos

```bash
python scripts/buscar-icono.py settings
python scripts/buscar-icono.py tema --cat "UI actions"
python scripts/buscar-icono.py menu_open --svg
python scripts/buscar-icono.py dark_mode --copy ./public/icons/
```

## Instalación

Clonar:

```bash
git clone https://github.com/limbercisneros/skill-antigravity.git ~/.gemini/config/skills/antigravity-ui-design-system
```

En Windows (PowerShell):

```powershell
git clone https://github.com/limbercisneros/skill-antigravity.git "$env:USERPROFILE\.gemini\config\skills\antigravity-ui-design-system"
```
