# Arquitectura de Código

Convenciones para implementar este sistema de diseño de forma limpia, mantenible y compatible.

## 1. Organización y nombres

- **Tokens globales**: un único archivo fuente (ej. `styles/tokens.css` o `globals.css`) con `[data-theme="dark"]` y `[data-theme="light"]` copiado de [colores-temas.md](../01-fundamentos/colores-temas.md).
- **Componentes**: un componente por archivo, nombres descriptivos en `PascalCase` (JS/TS) y clases CSS semánticas en `kebab-case` (ej. `.btn-primary`, `.group-card`, `.filter-chip`).
- **Estados explícitos**: usar atributos estándar (`disabled`, `aria-selected`, `aria-expanded`, `aria-invalid`, `aria-busy`, `aria-pressed`) como *hooks* de estilo siempre que sea posible.

## 2. Reglas de consumo de variables del sistema

- **Prohibido** hardcodear colores hex (`#000`, `#fff`, `#333`) o sombras arbitrarias dentro de componentes si existe un token en `colores-temas.md`.
- Usar siempre `var(--accent)` / `var(--accent-fg)` para marca e interacción, y `var(--success|danger|warning|info|purple|neutral)` exclusivamente para su estado semántico.
- En Tailwind CSS v4, mapear variables mediante `@theme inline` (ver `colores-temas.md`).

## 3. Dependencias y compatibilidad

- **Preferir CSS/HTML nativo**: evitar librerías pesadas para toggles, tabs, accordions o modales simples cuando `<dialog>`, `:focus-visible`, `accent-color`, `field-sizing` o CSS Grid basten.
- **Íconos**: una única librería outline; preferiblemente la colección local **Material Symbols Outlined** (`resources/icons/material-symbols-outlined/`, ver [material-symbols-outlined.md](../01-fundamentos/material-symbols-outlined.md) y `scripts/buscar-icono.py`). Alternativas válidas si el proyecto ya las incluye: `lucide` / `heroicons`.
- **Compatibilidad de navegadores**: usar versiones estables de Chrome, Edge, Firefox y Safari; incluir `-webkit-backdrop-filter` junto a `backdrop-filter`, `color-scheme`, `100dvh` y fallbacks cuando se use `field-sizing: content` o `:has()`.
- **Limpieza de eventos**: en frameworks SPA (React/Vue/Svelte), eliminar listeners globales y desconectar `ResizeObserver` / `IntersectionObserver` al desmontar.
