# Fechas y Horarios

Usa exclusivamente los tokens definidos en [colores-temas.md](../01-fundamentos/colores-temas.md).

## 1. Fecha única, hora y fecha+hora combinadas

- **Opción base**: `<input type="date" | "time" | "datetime-local" class="input">`. Aprovecha `color-scheme: dark` / `light` nativo automáticamente.
- **Calendario personalizado / embebido**:
  - Superficie: `.popover-menu` (o `.card` si es embebido), ancho `280px–304px`, `padding: 12px`.
  - Cabecera: mes/año (`14px` peso `600`, `--fg`) + botones `.btn-icon` anterior/siguiente.
  - Días de semana: `11px`, `--fg-subtle`, `uppercase`.
  - Celdas de día: `34px × 34px`, `border-radius: var(--radius-control)`, `tabular-nums`:
    - Hoy: `border: 1px solid var(--accent-border)`.
    - Seleccionado: `background: var(--accent); color: var(--accent-fg);`.
    - Fuera del mes: `color: var(--fg-subtle); opacity: 0.5;`.
    - Deshabilitado: `opacity: 0.35; cursor: not-allowed;`.

## 2. Selector de rango de fechas y rangos predefinidos

- **Rango**: inicio y fin en `--accent` / `--accent-fg`, días intermedios en `--accent-soft` sin bordes laterales internos.
- **Rangos predefinidos (presets)**: lista lateral o fila superior de botones `.btn-ghost --sm` (`Hoy`, `Últimos 7 días`, `Últimos 30 días`, `Este mes`, `Personalizado`). En móvil, mostrar como `<select>` o chips con scroll horizontal.

## 3. Selector de hora y zonas horarias

- **Hora**: columnas desplazables o selects compactos (`HH : MM`, formato 12h/24h según locale) con `tabular-nums`.
- **Zona horaria**: mostrar abreviatura y offset GMT/UTC explícito cuando afecte programación o eventos compartidos (ej. `America/Argentina/Buenos_Aires (UTC−3)`), con indicador discreto en `--fg-muted` junto al campo.
- **Accesibilidad**: teclas `ArrowLeft/Right/Up/Down`, `PageUp/PageDown`, `Home/End`, `Enter` y `Esc`.
