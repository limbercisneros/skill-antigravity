# Espaciado y Cuadrícula

Usa los tokens `--space-*` y `--radius-*` definidos en [colores-temas.md](./colores-temas.md).

## 1. Escala de márgenes, paddings y separaciones (base `4px` / `8px`)

| Token | Valor | Uso típico |
| :--- | :--- | :--- |
| `--space-1` | `4px` | Gap título-descripción, icono pequeño, micro-ajustes |
| `--space-2` | `8px` | Gap entre botones hermanos, label-input (`6px–8px`) |
| `--space-3` | `12px` | Padding interno de controles compactos, filas de tabla |
| `--space-4` | `16px` | Padding de fila de grupo, móvil lateral, gap de grillas |
| `--space-5` | `20px` | Padding de modales, separación entre secciones de sidebar |
| `--space-6` | `24px` | Separación entre bloques/tarjetas |
| `--space-8` | `32px` | Padding lateral de escritorio, separación mayor de grupos |
| `--space-10` | `40px` | Padding vertical de estados vacíos y cabeceras hero |

## 2. Radios de borde (`border-radius` en `px`)

Nunca uses `%` para rectángulos altos o tarjetas (evita esquinas deformadas).

| Elemento | Token | Valor |
| :--- | :--- | :--- |
| Ítem sidebar, tooltip, skeleton, alerta compacta | `--radius-sm` | `6px` |
| Botón rectangular, input, select, toast | `--radius-control` | `8px` |
| Grupo de filas, tabla, popover, CTA outlined | `--radius-group` | `12px` |
| Tarjeta estándar, KPI | `--radius-card` | `14px` |
| Modal, drawer, composer | `--radius-modal` / `--radius-composer` | `16px` |
| Segmentado deslizante | `--radius-segment` | `18px` |
| Track / indicador de nav flotante | `--radius-nav` / `--radius-nav-indicator` | `28px` / `35px` |
| Pills, switch, buscador, badge, `kbd`, chip | `--radius-pill` | `9999px` |
| Avatar, botón circular, thumb | — | `50%` |

## 3. Anchos máximos y sistema de columnas

- **Grid base**: 12 columnas en dashboards analíticos (`gap: 16px`–`24px`) o CSS Grid fluido `repeat(auto-fit, minmax(220px, 1fr))` para KPIs y catálogos.
- **Contenedores máximos**:
  - Login / flujo puntual: `420px`.
  - Modal estándar: `480px` (ancho `min(100%, 480px)`).
  - Ajustes / configuración: `680px`.
  - Lectura / editorial / chat: `780px`.
  - Dashboards / tablas anchas: `1280px`–`1440px`.
