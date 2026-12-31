# Botones

Usa exclusivamente los tokens definidos en [colores-temas.md](../01-fundamentos/colores-temas.md).

## 1. Taxonomía completa

| Variante | Clase | Estilo | Uso |
| :--- | :--- | :--- | :--- |
| **Primario (Azul)** | `.btn-primary` | `--accent` / `--accent-fg` | Acción principal única por grupo o vista |
| **Secundario tonal** | `.btn-secondary` | `--surface-control`, borde `--border`, `--fg-strong` | Acciones secundarias en filas, modales y toolbars |
| **Terciario / Outlined** | `.btn-outlined` | Transparente, borde `--border-control` + `kbd` opcional | Acción global en sidebar (`+ Nuevo...`) o alternativa ligera |
| **Fantasma (`ghost`)** | `.btn-ghost` | Sin fondo ni borde; hover `--surface-hover` | Acciones de bajo énfasis e íconos inline |
| **Destructivo** | `.btn-danger` | `--danger-soft`, borde `--danger-border`, `--danger` (hover sólido) | Eliminar, revocar, cancelar irreversible |
| **Con ícono / solo ícono** | `.btn-icon` | `34px × 34px` (`36px–40px` móvil), `aria-label` obligatorio | Cerrar `×`, `+`, `⋯`, acciones de fila |
| **Circulares (composer)** | `.btn-circle-primary` / `.btn-circle-stop` | `34px`, `50%`, invertido (`#fff`/`#090B0E`) o stop (`--danger`) | Enviar / detener en barra de comando |
| **Flotante (FAB)** | `.btn-fab` | `position: fixed`, `--accent`, `--shadow-modal`, `48px–52px`, `50%` | Acción principal móvil única |
| **Dividido (`split`)** | `.btn-split` | Primario + separador `1px` + botón chevron para menú | Acción principal con alternativas rápidas |
| **Grupo de botones** | `.btn-group` | Contenedor flex con bordes unidos y `--radius-control` exterior | Acciones relacionadas (`Vista`, `Día/Semana/Mes`) |

## 2. Snippets CSS base

```css
.btn-primary, .btn-secondary, .btn-outlined, .btn-ghost, .btn-danger {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  font-size: 13px;
  font-weight: 500;
  line-height: 1.2;
  padding: 7px 14px;
  border-radius: var(--radius-control);
  cursor: pointer;
  user-select: none;
  transition: background var(--dur-fast) var(--ease-ui),
              border-color var(--dur-fast) var(--ease-ui),
              color var(--dur-fast) var(--ease-ui),
              opacity var(--dur-fast) var(--ease-ui);
}

.btn-primary { background: var(--accent); border: 1px solid transparent; color: var(--accent-fg); }
.btn-primary:hover:not(:disabled) { background: var(--accent-hover); }

.btn-secondary { background: var(--surface-control); border: 1px solid var(--border); color: var(--fg-strong); }
.btn-secondary:hover:not(:disabled) { background: var(--surface-hover); border-color: var(--border-strong); }

.btn-outlined { background: transparent; border: 1px solid var(--border-control); color: var(--fg-strong); }
.btn-outlined:hover:not(:disabled) { background: var(--surface-hover); border-color: var(--border-strong); }

.btn-ghost { background: transparent; border: 1px solid transparent; color: var(--fg-secondary); padding: 6px 8px; }
.btn-ghost:hover:not(:disabled) { background: var(--surface-hover); color: var(--fg); }

.btn-danger { background: var(--danger-soft); border: 1px solid var(--danger-border); color: var(--danger); }
.btn-danger:hover:not(:disabled) { background: var(--danger-solid); border-color: var(--danger-solid); color: var(--danger-fg); }

.btn--pill { border-radius: var(--radius-pill); }
.btn--sm { font-size: 12px; padding: 5px 10px; }
.btn--lg { font-size: 14px; padding: 9px 18px; }
.btn--block { width: 100%; justify-content: space-between; }

.btn-primary:active:not(:disabled), .btn-secondary:active:not(:disabled),
.btn-outlined:active:not(:disabled), .btn-ghost:active:not(:disabled),
.btn-danger:active:not(:disabled) { opacity: 0.88; }

.btn-primary:focus-visible, .btn-secondary:focus-visible,
.btn-outlined:focus-visible, .btn-ghost:focus-visible,
.btn-danger:focus-visible, .btn-icon:focus-visible,
.btn-circle-primary:focus-visible, .btn-circle-stop:focus-visible,
.btn-fab:focus-visible { outline: 2px solid var(--accent-hover); outline-offset: 2px; }

.btn-primary:disabled, .btn-secondary:disabled, .btn-outlined:disabled,
.btn-ghost:disabled, .btn-danger:disabled, .btn-icon:disabled,
.btn-circle-primary:disabled, .btn-circle-stop:disabled { opacity: 0.45; cursor: not-allowed; }

.btn-icon, .btn-circle-primary, .btn-circle-stop {
  width: 34px; height: 34px; padding: 0; border: none;
  display: inline-grid; place-items: center; flex-shrink: 0;
  cursor: pointer; user-select: none; border-radius: var(--radius-control);
  transition: background var(--dur-fast) var(--ease-ui), opacity var(--dur-fast) var(--ease-ui);
}
.btn-icon { background: transparent; color: var(--fg-secondary); }
.btn-icon:hover:not(:disabled) { background: var(--surface-hover); color: var(--fg); }
.btn-circle-primary, .btn-circle-stop { border-radius: 50%; }
.btn-circle-primary { background: var(--inverted-bg); color: var(--inverted-fg); }
.btn-circle-stop { background: var(--surface-control); color: var(--danger); border: 1px solid var(--danger-border); }

.btn-fab {
  position: fixed; right: 20px; bottom: max(20px, env(safe-area-inset-bottom));
  z-index: var(--z-nav); width: 52px; height: 52px; border-radius: 50%;
  border: none; display: inline-grid; place-items: center; cursor: pointer;
  background: var(--accent); color: var(--accent-fg); box-shadow: var(--shadow-modal);
}
.btn-split { display: inline-flex; }
.btn-split > :first-child { border-top-right-radius: 0; border-bottom-right-radius: 0; }
.btn-split > :last-child { border-top-left-radius: 0; border-bottom-left-radius: 0; border-left: 1px solid rgba(255,255,255,0.25); padding-inline: 8px; }
.btn-group { display: inline-flex; }
.btn-group > button { border-radius: 0; }
.btn-group > button + button { margin-left: -1px; }
.btn-group > :first-child { border-radius: var(--radius-control) 0 0 var(--radius-control); }
.btn-group > :last-child { border-radius: 0 var(--radius-control) var(--radius-control) 0; }
```

## 3. Estado de carga en botón (`is-loading`)

- Mantener el ancho del botón para evitar saltos de layout.
- Añadir spinner `14px` (`.spinner`, ver [estados-interfaz.md](../05-superposiciones-feedback/estados-interfaz.md)), desactivar interacción (`disabled`, `aria-busy="true"`, `cursor: wait`) y texto en gerundio corto (ej. `Guardando…`).
