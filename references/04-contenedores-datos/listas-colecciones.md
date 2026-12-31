# Listas y Colecciones

Usa exclusivamente los tokens definidos en [colores-temas.md](../01-fundamentos/colores-temas.md).

## 1. Listas simples y con avatares/acciones

- Reutilizar `.group-card` + `.group-row` para listas limpias con divisores `1px solid var(--border-divider)`.
- Con avatar: avatar circular `28px–32px` a la izquierda + bloque texto (`min-width: 0`, `.truncate`) + estado o botones `.btn-icon` a la derecha.
- Filas clicables: hover `--surface-hover`, activa `--accent-soft` / `--surface-active`.

## 2. Listas reordenables por arrastre (`drag & drop`)

- Asa de arrastre explícita (ícono grip `16px` en `--fg-subtle`, `cursor: grab`; `grabbing` al arrastrar).
- Elemento arrastrado: `opacity: 0.9`, borde `1px solid var(--accent)`, `--shadow-popover`.
- Línea guía de inserción: `2px solid var(--accent)` con punto circular en el extremo.
- **Accesibilidad**: ofrecer alternativa por teclado (mover arriba/abajo con flechas o menú) y anunciar la nueva posición en `aria-live="polite"`.

## 3. Líneas de tiempo (`timeline`) e historiales de actividad

- Eje vertical `1px solid var(--border-divider)` alineado al centro de nodos circulares (`8px–10px` o ícono `24px` con fondo `--surface-elevated` y borde `--border`).
- Nodo coloreado según evento (`--accent`, `--success`, `--warning`, `--danger`, `--purple`).
- Marca de tiempo en `12px`, `--fg-muted`, `tabular-nums`.

## 4. Vistas de árbol jerárquico (`tree view`)

- Sangría de `16px` por nivel con guía vertical opcional en `var(--border-divider)`.
- Chevron expandible `14px` antes del ícono de carpeta/nodo; `role="tree"`, `role="treeitem"`, `aria-expanded` y navegación completa por flechas (`ArrowUp/Down/Left/Right`).
