# Colores y Temas

Fuente única de verdad de color, superficies, bordes, estados semánticos, series `--chart-*`, capas `--z-*` y base CSS del sistema unificado inspirado en **Antigravity Desktop (alto contraste / *Strong*)**.

> **Un solo lenguaje visual**: acento único interactivo **Azul**. **Dos modos oficiales de alto contraste**: `[data-theme="dark"]` (por defecto) y `[data-theme="light"]`. Ningún otro archivo debe redefinir `:root`.

## 1. Paletas primitivas (referencia base)

- **Escala neutra fría**: `#090B0E` · `#0B0C0F` · `#0E0F12` · `#131418` · `#1B1D24` · `#232630` · `#2B2E36` · `#2D313E` · `#2F333D` · `#323746` · `#3B404D` · `#464C5B` · `#636E80` · `#747D8F` · `#8E98A8` · `#9BA3B4` · `#BDC4D0` · `#C5CBD6` · `#CBD1DC` · `#CED6E4` · `#D5DAE2` · `#D8DEE8` · `#E6EAF0` · `#F0F2F7` · `#F1F3F6` · `#F4F6F9` · `#FFFFFF`.
- **Azul (marca / interacción)**: `#1E3A8A` · `#1E40AF` · `#1D4ED8` · `#2563EB` · `#3B82F6` · `#60A5FA` · `#93C5FD`.
- **Verde (`success`)**: `#15803D` · `#16A34A` · `#4ADE80`.
- **Rojo (`danger`)**: `#B91C1C` · `#DC2626` · `#F87171`.
- **Amarillo precaución (`warning`)**: `#A16207` · `#CA8A04` · `#FACC15`.
- **Cian (`info`)**: `#0369A1` · `#38BDF8`.
- **Violeta (`purple` / IA)**: `#7E22CE` · `#C084FC`.

## 2. Superficies, tinta y bordes semánticos

| Categoría | Token | Modo Oscuro (`dark`) | Modo Claro (`light`) | Uso |
| :--- | :--- | :--- | :--- | :--- |
| Superficie | `--bg` | `#0B0C0F` | `#FFFFFF` | Lienzo principal |
| Superficie | `--sidebar` | `#131418` | `#F1F3F6` | Navegación lateral (separación por luminancia) |
| Superficie | `--card` | `#0E0F12` | `#FFFFFF` | Tarjetas, grupos de filas, tablas, modales |
| Superficie | `--surface-elevated` | `#1B1D24` | `#F4F6F9` | Composer, popovers, toasts, cabeceras `th` |
| Superficie | `--surface-overlay` | `rgba(27,29,36,0.86)` | `rgba(255,255,255,0.88)` | Nav flotante con blur |
| Superficie | `--surface-control` | `#232630` | `#E6EAF0` | Botones secundarios, select pill, skeletons |
| Superficie | `--surface-hover` | `#2D313E` | `#D8DEE8` | Hover de controles y filas |
| Superficie | `--surface-active` | `#323746` | `#CED6E4` | Ítem activo de sidebar |
| Superficie | `--surface-track` | `rgba(255,255,255,0.22)` | `rgba(15,23,42,0.20)` | Track vacío de switch/slider/progreso/donut |
| Superficie | `--surface-kbd` | `rgba(255,255,255,0.12)` | `rgba(15,23,42,0.08)` | Chips `kbd` y contadores |
| Superficie | `--backdrop` | `rgba(0,0,0,0.72)` | `rgba(9,11,14,0.45)` | Velo de modales y drawers |
| Superficie | `--inverted-bg` / `--inverted-fg` | `#FFFFFF` / `#090B0E` | `#090B0E` / `#FFFFFF` | Botón circular principal del composer |
| Tinta | `--fg` | `#FFFFFF` | `#090B0E` | Títulos, cifras, estado activo (≥ 19:1) |
| Tinta | `--fg-strong` | `#F0F2F7` | `#141820` | Títulos de fila, labels, botones |
| Tinta | `--fg-secondary` | `#CBD1DC` | `#2D3542` | Cuerpo, menú inactivo, celdas (≥ 12:1) |
| Tinta | `--fg-muted` | `#9BA3B4` | `#4B5565` | Descripciones, subtítulos, ejes (≥ 7.5:1) |
| Tinta | `--fg-subtle` | `#747D8F` | `#636E80` | Micro-títulos, placeholders (≥ 4.7:1) |
| Tinta | `--code-fg` | `#93C5FD` | `#1E3A8A` | Código inline, rutas, IDs |
| Borde | `--border` | `#2B2E36` | `#C5CBD6` | Contorno general de paneles y controles |
| Borde | `--border-card` | `#2F333D` | `#BDC4D0` | Contorno de tarjetas y tablas |
| Borde | `--border-divider` | `#242730` | `#D5DAE2` | Divisores horizontales entre filas |
| Borde | `--border-strong` | `#464C5B` | `#8E98A8` | Modales, popovers, hover de borde |
| Borde | `--border-control` | `#3B404D` | `#9BA4B4` | Inputs, selects, switches apagados |
| Borde | `--border-active` | `rgba(255,255,255,0.85)` | `rgba(9,11,14,0.82)` | Marco de indicador deslizante |

## 3. Acento único (Azul) y estados semánticos

| Rol | Oscuro | Claro | Cuándo usar |
| :--- | :--- | :--- | :--- |
| **`accent` (Azul)** | `#2563EB` / hover `#3B82F6` / link `#60A5FA` / fg `#FFFFFF` | `#1D4ED8` / hover `#1E40AF` / link `#1D4ED8` / fg `#FFFFFF` | Única marca e interacción (primarios, links, ON, focus) |
| **`success` (Verde)** | `#4ADE80` / solid `#16A34A` (`#fff`) | `#15803D` / solid `#15803D` (`#fff`) | Completado, sano, aprobado, añadido |
| **`danger` (Rojo)** | `#F87171` / solid `#DC2626` (`#fff`) | `#B91C1C` / solid `#B91C1C` (`#fff`) | Error, destructivo, stop, eliminado |
| **`warning` (Amarillo)** | `#FACC15` / solid `#CA8A04` (`#090B0E`) | `#A16207` / solid `#A16207` (`#fff`) | Precaución no bloqueante, cuota alta |
| **`info` (Cian)** | `#38BDF8` | `#0369A1` | Avisos informativos, tips, sincronizando |
| **`purple` (Violeta)** | `#C084FC` | `#7E22CE` | Agentes/IA, automatizaciones, categorías |
| **`neutral` (Pizarra)** | `#CBD1DC` | `#334155` | Pausado, borrador, pendiente, inactivo |

## 4. Política de modos (Claro / Oscuro / Alto contraste)

- El sistema aplica **alto contraste (*Strong*) de fábrica** tanto en `[data-theme="dark"]` como en `[data-theme="light"]`.
- Si el usuario no fija atributo, el modo por defecto es `dark`. Respeta `@media (prefers-color-scheme: light)` solo si la app ofrece opción **Sistema**.
- Bajo `@media (forced-colors: active)`, los bordes y focos delegan en colores del sistema (`CanvasText`, `Highlight`).

## 5. Bloque CSS `:root`, temas y mapeo Tailwind v4

```css
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600&display=swap');

:root {
  /* Tipografía */
  --font-sans: 'Inter', system-ui, -apple-system, sans-serif;
  --font-mono: 'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, monospace;

  /* Espaciado base (múltiplos de 4px) */
  --space-1: 4px;
  --space-2: 8px;
  --space-3: 12px;
  --space-4: 16px;
  --space-5: 20px;
  --space-6: 24px;
  --space-8: 32px;
  --space-10: 40px;

  /* Radios */
  --radius-sm: 6px;
  --radius-control: 8px;
  --radius-group: 12px;
  --radius-card: 14px;
  --radius-modal: 16px;
  --radius-composer: 16px;
  --radius-segment: 18px;
  --radius-nav: 28px;
  --radius-nav-indicator: 35px;
  --radius-badge: 9999px;
  --radius-pill: 9999px;

  /* Movimiento */
  --ease-ui: ease;
  --ease-enter: cubic-bezier(0.16, 1, 0.3, 1);
  --ease-exit: cubic-bezier(0.4, 0, 1, 1);
  --dur-instant: 0.1s;
  --dur-fast: 0.18s;
  --dur-mid: 0.24s;
  --dur-slider: 0.28s;
  --dur-slow: 0.36s;

  /* Capas z-index */
  --z-base: 0;
  --z-sticky: 10;
  --z-header: 50;
  --z-dropdown: 100;
  --z-drawer: 850;
  --z-nav: 900;
  --z-modal: 1000;
  --z-tooltip: 1050;
  --z-toast: 1100;
}

/* MODO OSCURO (Alto Contraste / Strong) — por defecto */
:root,
[data-theme="dark"] {
  color-scheme: dark;

  --bg: #0B0C0F;
  --sidebar: #131418;
  --card: #0E0F12;
  --surface-elevated: #1B1D24;
  --surface-overlay: rgba(27, 29, 36, 0.86);
  --surface-control: #232630;
  --surface-hover: #2D313E;
  --surface-active: #323746;
  --surface-track: rgba(255, 255, 255, 0.22);
  --surface-kbd: rgba(255, 255, 255, 0.12);
  --backdrop: rgba(0, 0, 0, 0.72);
  --inverted-bg: #FFFFFF;
  --inverted-fg: #090B0E;

  --fg: #FFFFFF;
  --fg-strong: #F0F2F7;
  --fg-secondary: #CBD1DC;
  --fg-muted: #9BA3B4;
  --fg-subtle: #747D8F;
  --code-fg: #93C5FD;

  --border: #2B2E36;
  --border-card: #2F333D;
  --border-divider: #242730;
  --border-strong: #464C5B;
  --border-control: #3B404D;
  --border-active: rgba(255, 255, 255, 0.85);

  --accent: #2563EB;
  --accent-hover: #3B82F6;
  --accent-fg: #FFFFFF;
  --accent-soft: rgba(59, 130, 246, 0.16);
  --accent-border: rgba(96, 165, 250, 0.55);
  --accent-ring: rgba(96, 165, 250, 0.45);
  --link: #60A5FA;

  --success: #4ADE80;
  --success-solid: #16A34A;
  --success-fg: #FFFFFF;
  --success-soft: rgba(74, 222, 128, 0.14);
  --success-border: rgba(74, 222, 128, 0.48);

  --danger: #F87171;
  --danger-solid: #DC2626;
  --danger-fg: #FFFFFF;
  --danger-soft: rgba(248, 113, 113, 0.14);
  --danger-border: rgba(248, 113, 113, 0.50);

  --warning: #FACC15;
  --warning-solid: #CA8A04;
  --warning-fg: #090B0E;
  --warning-soft: rgba(250, 204, 21, 0.14);
  --warning-border: rgba(250, 204, 21, 0.48);

  --info: #38BDF8;
  --info-soft: rgba(56, 189, 248, 0.14);
  --info-border: rgba(56, 189, 248, 0.48);

  --purple: #C084FC;
  --purple-soft: rgba(192, 132, 252, 0.14);
  --purple-border: rgba(192, 132, 252, 0.48);

  --neutral: #CBD1DC;
  --neutral-soft: rgba(255, 255, 255, 0.08);
  --neutral-border: rgba(255, 255, 255, 0.24);

  --chart-1: #60A5FA;
  --chart-2: #4ADE80;
  --chart-3: #38BDF8;
  --chart-4: #C084FC;
  --chart-5: #F87171;
  --chart-6: #FACC15;

  --shadow-card: none;
  --shadow-popover: 0 12px 32px rgba(0, 0, 0, 0.58);
  --shadow-modal: 0 24px 64px rgba(0, 0, 0, 0.72);
  --shadow-indicator: 0 2px 10px rgba(0, 0, 0, 0.55);
  --blur-overlay: blur(10px);
  --blur-modal: blur(4px);
}

/* MODO CLARO (Alto Contraste / Strong) */
[data-theme="light"] {
  color-scheme: light;

  --bg: #FFFFFF;
  --sidebar: #F1F3F6;
  --card: #FFFFFF;
  --surface-elevated: #F4F6F9;
  --surface-overlay: rgba(255, 255, 255, 0.88);
  --surface-control: #E6EAF0;
  --surface-hover: #D8DEE8;
  --surface-active: #CED6E4;
  --surface-track: rgba(15, 23, 42, 0.20);
  --surface-kbd: rgba(15, 23, 42, 0.08);
  --backdrop: rgba(9, 11, 14, 0.45);
  --inverted-bg: #090B0E;
  --inverted-fg: #FFFFFF;

  --fg: #090B0E;
  --fg-strong: #141820;
  --fg-secondary: #2D3542;
  --fg-muted: #4B5565;
  --fg-subtle: #636E80;
  --code-fg: #1E3A8A;

  --border: #C5CBD6;
  --border-card: #BDC4D0;
  --border-divider: #D5DAE2;
  --border-strong: #8E98A8;
  --border-control: #9BA4B4;
  --border-active: rgba(9, 11, 14, 0.82);

  --accent: #1D4ED8;
  --accent-hover: #1E40AF;
  --accent-fg: #FFFFFF;
  --accent-soft: rgba(29, 78, 216, 0.10);
  --accent-border: rgba(29, 78, 216, 0.45);
  --accent-ring: rgba(29, 78, 216, 0.32);
  --link: #1D4ED8;

  --success: #15803D;
  --success-solid: #15803D;
  --success-fg: #FFFFFF;
  --success-soft: rgba(21, 128, 61, 0.10);
  --success-border: rgba(21, 128, 61, 0.42);

  --danger: #B91C1C;
  --danger-solid: #B91C1C;
  --danger-fg: #FFFFFF;
  --danger-soft: rgba(185, 28, 28, 0.10);
  --danger-border: rgba(185, 28, 28, 0.45);

  --warning: #A16207;
  --warning-solid: #A16207;
  --warning-fg: #FFFFFF;
  --warning-soft: rgba(161, 98, 7, 0.10);
  --warning-border: rgba(161, 98, 7, 0.42);

  --info: #0369A1;
  --info-soft: rgba(3, 105, 161, 0.10);
  --info-border: rgba(3, 105, 161, 0.40);

  --purple: #7E22CE;
  --purple-soft: rgba(126, 34, 206, 0.10);
  --purple-border: rgba(126, 34, 206, 0.40);

  --neutral: #334155;
  --neutral-soft: rgba(15, 23, 42, 0.06);
  --neutral-border: rgba(15, 23, 42, 0.24);

  --chart-1: #1D4ED8;
  --chart-2: #15803D;
  --chart-3: #0369A1;
  --chart-4: #7E22CE;
  --chart-5: #B91C1C;
  --chart-6: #A16207;

  --shadow-card: none;
  --shadow-popover: 0 10px 28px rgba(15, 23, 42, 0.14);
  --shadow-modal: 0 24px 60px rgba(15, 23, 42, 0.22);
  --shadow-indicator: 0 2px 8px rgba(15, 23, 42, 0.16);
  --blur-overlay: blur(10px);
  --blur-modal: blur(4px);
}

*, *::before, *::after { box-sizing: border-box; }
body {
  margin: 0;
  background: var(--bg);
  color: var(--fg);
  font-family: var(--font-sans);
  -webkit-font-smoothing: antialiased;
  text-rendering: optimizeLegibility;
}
button, input, select, textarea { font-family: inherit; }
::selection { background: var(--accent-soft); color: var(--fg); }
* { scrollbar-width: thin; scrollbar-color: var(--border-strong) transparent; }
*::-webkit-scrollbar { width: 8px; height: 8px; }
*::-webkit-scrollbar-track { background: transparent; }
*::-webkit-scrollbar-thumb { background: var(--border-strong); border-radius: 9999px; }
```

### Mapeo Tailwind CSS v4 (`@theme`)

```css
@theme inline {
  --color-bg: var(--bg);
  --color-sidebar: var(--sidebar);
  --color-card: var(--card);
  --color-elevated: var(--surface-elevated);
  --color-control: var(--surface-control);
  --color-fg: var(--fg);
  --color-fg-strong: var(--fg-strong);
  --color-fg-secondary: var(--fg-secondary);
  --color-fg-muted: var(--fg-muted);
  --color-border: var(--border);
  --color-border-card: var(--border-card);
  --color-border-divider: var(--border-divider);
  --color-accent: var(--accent);
  --color-accent-hover: var(--accent-hover);
  --color-accent-fg: var(--accent-fg);
  --color-link: var(--link);
  --color-success: var(--success);
  --color-danger: var(--danger);
  --color-warning: var(--warning);
  --color-info: var(--info);
  --color-purple: var(--purple);
  --font-sans: var(--font-sans);
  --font-mono: var(--font-mono);
}
```
