# Selectores y Opciones

Usa exclusivamente los tokens definidos en [colores-temas.md](../01-fundamentos/colores-temas.md).

## 1. Desplegables (`select`, pill y múltiples)

- **Select estándar**: fondo `--card`, borde `1px solid var(--border-control)`, radio `--radius-control` (`8px`), `padding: 8px 32px 8px 12px`. En móvil usar `font-size: 16px` (evita zoom iOS).
- **Select pill (filas de ajustes)**: `height: 30px`, `border-radius: var(--radius-pill)`, fondo `--surface-control`, borde `1px solid var(--border)`, chevron outline `14px` a la derecha.
- **Múltiple / con búsqueda y creación (Combobox)**: panel `.popover-menu` con `.search-pill` arriba, opciones con check alineado a la derecha, chips eliminables para seleccionados y opción final `+ Crear "…"` cuando no exista coincidencia. Navegación completa por flechas, `Enter` y `Esc`.

## 2. Casillas de verificación y botones de radio

```css
.check-row {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  font-size: 13px;
  color: var(--fg-secondary);
  cursor: pointer;
  user-select: none;
}
.check-row input[type="checkbox"],
.check-row input[type="radio"] {
  accent-color: var(--accent);
  width: 16px;
  height: 16px;
  cursor: pointer;
}
.check-row:has(input:disabled) { opacity: 0.45; cursor: not-allowed; }
```

- Soportar estado `indeterminate` en checkboxes padre de selección masiva.

## 3. Interruptores (`toggle`)

```css
.toggle { position: relative; display: inline-block; width: 42px; height: 24px; flex-shrink: 0; cursor: pointer; user-select: none; }
.toggle input { position: absolute; opacity: 0; width: 0; height: 0; }
.toggle-track {
  position: absolute; inset: 0; border-radius: var(--radius-pill);
  background: var(--surface-track); border: 1px solid var(--border-control);
  transition: background var(--dur-fast) var(--ease-ui), border-color var(--dur-fast) var(--ease-ui);
}
.toggle-track::before {
  content: ""; position: absolute; width: 16px; height: 16px; left: 3px; top: 3px;
  border-radius: 50%; background: #FFFFFF; box-shadow: 0 1px 2px rgba(0,0,0,0.35);
  transition: transform var(--dur-fast) var(--ease-ui);
}
.toggle input:checked + .toggle-track { background: var(--accent); border-color: var(--accent); }
.toggle input:checked + .toggle-track::before { transform: translateX(18px); }
.toggle input:focus-visible + .toggle-track { box-shadow: 0 0 0 3px var(--accent-ring); }
.toggle input:disabled + .toggle-track { opacity: 0.45; cursor: not-allowed; }
```

## 4. Selectores segmentados y selector de tema

### 4.1 Control segmentado genérico

```css
.segmented-pill {
  display: inline-flex; align-items: center; padding: 3px; gap: 2px;
  border-radius: var(--radius-pill); background: var(--card); border: 1px solid var(--border);
}
.segmented-pill button {
  height: 26px; display: inline-flex; align-items: center; justify-content: center;
  padding: 0 12px; border: 1px solid transparent; border-radius: var(--radius-pill);
  background: transparent; color: var(--fg-secondary); font-size: 12.5px; font-weight: 500;
  cursor: pointer; user-select: none;
  transition: background var(--dur-fast) var(--ease-ui), border-color var(--dur-fast) var(--ease-ui), color var(--dur-fast) var(--ease-ui);
}
.segmented-pill--icons button { width: 34px; height: 28px; padding: 0; }
.segmented-pill button.active,
.segmented-pill button[aria-checked="true"] {
  background: var(--surface-control);
  border-color: var(--border-strong);
  color: var(--fg);
}
.segmented-pill button:focus-visible { outline: 2px solid var(--accent-hover); outline-offset: 2px; }
```

Para la versión **deslizable con arrastre táctil**, ver [pastilla-deslizante.md](../pastilla-deslizante.md).

### 4.2 Selector de tema — patrón obligatorio

Siempre que una interfaz soporte cambio de tema (`dark`, `light`, `system`), **debe** utilizar exactamente este selector. Prohibido sustituirlo por un `<select>`, un interruptor binario, botones con texto o cambiar el orden de las opciones.

- **Disposición en fila de ajuste o menú (`.theme-row`)**: contenedor horizontal de ancho completo (`display: flex; align-items: center; justify-content: space-between; gap: 16px; min-height: 48px; padding: 12px 16px;`), delimitado por divisores horizontales `1px solid var(--border-divider)` cuando integra un panel o menú.
  - **Izquierda**: etiqueta `Tema` (`13.5px–14px`, peso `600`, `--fg`).
  - **Derecha**: cápsula `.segmented-pill.segmented-pill--icons.theme-segmented`.
- **Variante compacta sin etiqueta**: permitida únicamente en la barra superior (`navbar`) o dentro de espacios estrechos donde no quepa una fila completa; conserva la misma cápsula de 3 íconos.
- **Cápsula de 3 íconos en orden fijo (obligatorio)**:
  1. **Sistema** (`data-theme-option="system"`): ícono lineal outline de **monitor**.
  2. **Claro** (`data-theme-option="light"`): ícono lineal outline de **sol**.
  3. **Oscuro** (`data-theme-option="dark"`): ícono lineal outline de **luna**.
- **Anatomía visual**:
  - Pista exterior tipo píldora (`border-radius: var(--radius-pill)`), fondo `--card`, borde fino `1px solid var(--border)` y padding interno `3px`.
  - Los 3 botones son solo-ícono outline (`15px–16px`, `stroke-width: 1.6px–1.75px`, `aria-hidden="true"`).
  - La **opción activa** se destaca con una cápsula/círculo elevado interno (`background: var(--surface-control); border: 1px solid var(--border-strong); border-radius: var(--radius-pill); color: var(--fg);`).
  - Las opciones inactivas permanecen sin relleno ni borde, con ícono en `--fg-muted` que pasa a `--fg` al `:hover`.
- **Accesibilidad**: contenedor con `role="radiogroup" aria-label="Tema"`; cada botón con `type="button"`, `role="radio"`, `aria-checked="true|false"` y `aria-label` descriptivo (`"Tema del sistema"`, `"Tema claro"`, `"Tema oscuro"`). Navegación por flechas y foco visible.
- **Comportamiento**: `system` sigue `prefers-color-scheme`; `light` y `dark` fijan `data-theme="light"` o `data-theme="dark"` en `<html>` y persisten la elección del usuario (ej. `localStorage`).

```html
<div class="theme-row">
  <span class="theme-label" id="label-tema">Tema</span>
  <div class="segmented-pill segmented-pill--icons theme-segmented" role="radiogroup" aria-labelledby="label-tema">
    <button type="button" role="radio" aria-checked="false" aria-label="Tema del sistema" data-theme-option="system">
      <!-- Ícono outline: monitor -->
    </button>
    <button type="button" role="radio" aria-checked="false" aria-label="Tema claro" data-theme-option="light">
      <!-- Ícono outline: sol -->
    </button>
    <button type="button" role="radio" aria-checked="true" aria-label="Tema oscuro" data-theme-option="dark" class="active">
      <!-- Ícono outline: luna -->
    </button>
  </div>
</div>
```

```css
.theme-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
  min-height: 48px;
  padding: 12px 16px;
  border-top: 1px solid var(--border-divider);
  border-bottom: 1px solid var(--border-divider);
}
.theme-label { font-size: 13.5px; font-weight: 600; color: var(--fg); }
.theme-segmented { flex-shrink: 0; }
.theme-segmented button { color: var(--fg-muted); }
.theme-segmented button:hover:not(.active):not([aria-checked="true"]) { color: var(--fg); }
```

## 5. Controles deslizantes (simples y de rango)

```css
.range-control { display: flex; align-items: center; gap: 12px; }
.range-slider {
  -webkit-appearance: none; appearance: none; width: 100%; height: 4px;
  border-radius: var(--radius-pill);
  background: linear-gradient(to right, var(--accent) 0%, var(--accent) var(--progress, 50%), var(--surface-track) var(--progress, 50%), var(--surface-track) 100%);
  outline: none; cursor: pointer;
}
.range-slider::-webkit-slider-thumb, .range-slider::-moz-range-thumb {
  -webkit-appearance: none; appearance: none; width: 14px; height: 14px;
  border: 2px solid var(--bg); border-radius: 50%; background: var(--accent);
}
.range-slider:focus-visible::-webkit-slider-thumb,
.range-slider:focus-visible::-moz-range-thumb { box-shadow: 0 0 0 4px var(--accent-ring); }
.range-value { min-width: 3.2em; text-align: right; font-size: 12.5px; color: var(--fg-secondary); font-variant-numeric: tabular-nums; }
```

- **Slider de rango (dos thumbs)**: mismo track, segmento activo entre `min` y `max` en `--accent`; mostrar ambos valores en `tabular-nums`.

## 6. Selectores de color y valoraciones

- **Selector de color**: grilla de muestras circulares (`24px`, borde `--border-strong` en activa + check contrastado) + input hexadecimal (`--font-mono`, validación `#RRGGBB`) con vista previa en vivo.
- **Valoraciones (estrellas / escala)**: botones outline `20px–24px` (`role="radiogroup"`), estado activo en `--warning` o `--accent`, área clicable mínima `32px`, `aria-label="3 de 5"`.
