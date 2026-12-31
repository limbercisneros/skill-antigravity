# Estados de Interfaz

Usa exclusivamente los tokens definidos en [colores-temas.md](../01-fundamentos/colores-temas.md).

## 1. Matriz de estados de interacción

| Estado | Regla visual |
| :--- | :--- |
| **Reposo** | Token base (`--card`, `--surface-control`, `--fg-secondary`) |
| **Cursor encima (`hover`)** | `--surface-hover`, `--accent-hover` o `--border-strong` |
| **Enfoque (`focus-visible`)** | `outline: 2px solid var(--accent-hover); outline-offset: 2px;` (inputs/toggles/sliders: `box-shadow: 0 0 0 3px var(--accent-ring)`) |
| **Activo (`active`)** | `opacity: 0.88` (circulares `0.82`) |
| **Seleccionado** | `--accent-soft` + `--accent-border` o `--surface-active` |
| **Deshabilitado** | `opacity: 0.45`, sin hover, `cursor: not-allowed` |
| **Cargando** | `aria-busy="true"`, `cursor: wait`, `.spinner` o `.skeleton` |

## 2. Skeletons, spinners y barras de progreso

```css
.skeleton { position: relative; overflow: hidden; border-radius: var(--radius-sm); background: var(--surface-control); }
.skeleton::after {
  content: ""; position: absolute; inset: 0; transform: translateX(-100%);
  background: linear-gradient(90deg, transparent, var(--surface-hover), transparent);
  animation: ag-shimmer 1.4s infinite;
}
@keyframes ag-shimmer { 100% { transform: translateX(100%); } }

.spinner {
  width: 16px; height: 16px; border-radius: 50%; flex-shrink: 0;
  border: 2px solid var(--surface-track); border-top-color: var(--accent);
  animation: ag-spin 0.7s linear infinite;
}
@keyframes ag-spin { to { transform: rotate(360deg); } }

.progress-track { width: 100%; height: 6px; border-radius: var(--radius-pill); background: var(--surface-track); overflow: hidden; }
.progress-fill { height: 100%; border-radius: var(--radius-pill); background: var(--accent); transition: width var(--dur-mid) var(--ease-ui); }
.progress-fill--success { background: var(--success-solid); }
.progress-fill--warning { background: var(--warning-solid); }
.progress-fill--danger  { background: var(--danger-solid); }
```

## 3. Estados vacíos y vistas de error

```css
.state-panel {
  display: flex; flex-direction: column; align-items: center; justify-content: center;
  gap: 10px; padding: 40px 24px; text-align: center;
  background: var(--card); border: 1px dashed var(--border-strong);
  border-radius: var(--radius-group); color: var(--fg-muted);
}
.state-panel h3 { margin: 0; font-size: 15px; font-weight: 600; color: var(--fg); }
.state-panel p { margin: 0; max-width: 360px; font-size: 13px; }
.state-panel--error { border-color: var(--danger-border); background: var(--danger-soft); }
```

- **Sin datos**: ícono outline `36px` + qué va aquí + CTA primario (`Crear …`).
- **Sin coincidencias**: mostrar consulta aplicada + botón secundario `Limpiar filtros`.
- **Sin permisos (403)**: explicar qué rol falta + acción `Solicitar acceso` o `Volver`.
- **Error de ruta (404) / servidor (500) / sin conexión**: código en `--font-mono`, causa breve en lenguaje simple y botón `Reintentar` o `Volver al inicio`.
