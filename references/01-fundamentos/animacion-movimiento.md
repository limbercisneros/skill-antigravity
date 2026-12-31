# Animación y Movimiento

Usa los tokens `--dur-*` y `--ease-*` definidos en [colores-temas.md](./colores-temas.md).

## 1. Duraciones y curvas

| Token | Valor | Uso |
| :--- | :--- | :--- |
| `--dur-instant` | `0.1s` | Presión/clic inmediato, cambio de opacidad en `active` |
| `--dur-fast` | `0.18s` | Hover, foco, toggles, botones, nav items, chevron de acordeón |
| `--dur-mid` | `0.24s` | Tabs, barras de progreso, expansión de paneles |
| `--dur-slider` | `0.28s` | Deslizamiento de pastilla `.btn-on` y subrayado de tab |
| `--dur-slow` | `0.36s` | Apertura/cierre de drawers y modales |
| `--ease-ui` | `ease` | Transiciones simétricas de color/borde |
| `--ease-enter` | `cubic-bezier(0.16, 1, 0.3, 1)` | Entradas suaves (desaceleración) |
| `--ease-exit` | `cubic-bezier(0.4, 0, 1, 1)` | Salidas rápidas (aceleración) |

## 2. Transiciones de entrada/salida y microinteracciones

- **Modales**: opacidad `0 → 1` en backdrop y `translateY(8px) scale(0.98) → none` en panel con `--ease-enter`.
- **Drawers**: `translateX(100%) → 0` (derecho) o `translateY(100%) → 0` (inferior móvil).
- **Popovers/tooltips**: opacidad + `scale(0.96) → 1` desde el origen del disparador (`--dur-fast`).
- **Toasts**: entrada deslizante desde abajo/derecha y salida suave al expirar o descartar.
- **Animar solo propiedades compuestas**: preferir `transform` y `opacity` (evitar animar `width`/`height`/`top`/`left` en bucles).
- **Gestos táctiles**: usar `touch-action: pan-y` en deslizamientos horizontales (ver [pastilla-deslizante.md](../pastilla-deslizante.md)).

## 3. Reducción de movimiento (obligatorio)

```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    transition-duration: 0.01ms !important;
    animation-duration: 0.01ms !important;
    scroll-behavior: auto !important;
  }
}
```
