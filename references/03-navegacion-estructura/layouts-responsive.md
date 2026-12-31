# Layouts y Responsive

Usa los tokens de [colores-temas.md](../01-fundamentos/colores-temas.md) y la escala de [espaciado-cuadricula.md](../01-fundamentos/espaciado-cuadricula.md).

## 1. Puntos de quiebre (`breakpoints`)

| Rango | Condición | Comportamiento |
| :--- | :--- | :--- |
| **Móvil** | `< 640px` | 1 columna (`1fr`), padding lateral `16px`, sidebar en drawer, acciones en barra inferior con `safe-area`. |
| **Tablet** | `640px`–`1023px` | Grillas de 2 columnas; sidebar colapsable o riel de íconos `56px`. |
| **Escritorio** | `≥ 1024px` | Shell Antigravity de 2 o 3 paneles: sidebar (`236px`) + central (`minmax(0, 1fr)`) + auxiliar derecho opcional (`320px–420px`). |
| **Ancho** | `≥ 1440px` | Contenedores con `max-width` centrado para preservar longitud cómoda de lectura. |

## 2. Cabeceras fijas y paneles divididos redimensionables

- **Cabeceras fijas (`sticky`)**: `position: sticky; top: 0; z-index: var(--z-header);` con fondo opaco `--bg` y `border-bottom: 1px solid var(--border-divider)`. Usar `scroll-margin-top` en anclas internas para no quedar ocultas bajo el header.
- **Paneles divididos redimensionables**: divisor vertical de `4px` de área clicable (línea visible de `1px` en `--border-divider`, cambia a `--accent` en hover/arrastre, `cursor: col-resize`, `role="separator"`). Persistir ancho elegido y respetar `min-width` / `max-width`.

## 3. Adaptación de grillas y márgenes seguros (`safe areas`)

- Grillas fluidas: `grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 16px;`.
- Filas de controles: `flex-wrap: wrap` en `< 768px`.
- En móvil con muesca o barra de gestos: usar `env(safe-area-inset-top)`, `env(safe-area-inset-bottom)`, `env(safe-area-inset-left)` y `env(safe-area-inset-right)` en cabeceras, barras inferiores, drawers y toasts. Usar `100dvh` en lugar de `100vh`.
