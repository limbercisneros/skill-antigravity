# Contenido Editorial

Usa los tokens de [colores-temas.md](../01-fundamentos/colores-temas.md) y la escala de [tipografia.md](../01-fundamentos/tipografia.md).

## 1. Texto extenso y encabezados internos

- Ancho máximo de lectura: **`65ch–72ch`** (`max-width: 780px`), `font-size: 14px–15px`, `line-height: 1.65`, color `--fg-secondary`.
- Separación vertical: `margin-bottom: 14px` entre párrafos, `margin-top: 28px` antes de `h2`, `20px` antes de `h3`.
- Listas anidadas (`ul`/`ol`): sangría `20px`, `gap: 6px` entre ítems, marcadores en `--fg-muted`.

## 2. Citas, callouts y bloques de código

```css
.prose blockquote {
  margin: 16px 0;
  padding: 8px 16px;
  border-left: 3px solid var(--accent);
  color: var(--fg-muted);
  background: var(--accent-soft);
  border-radius: 0 var(--radius-sm) var(--radius-sm) 0;
}

.code-block {
  position: relative;
  margin: 16px 0;
  border: 1px solid var(--border-card);
  border-radius: var(--radius-group);
  background: var(--surface-elevated);
  overflow: hidden;
}
.code-block-header {
  display: flex; align-items: center; justify-content: space-between;
  padding: 6px 12px; border-bottom: 1px solid var(--border-divider);
  font-size: 11.5px; color: var(--fg-muted); font-family: var(--font-mono);
}
.code-block pre {
  margin: 0; padding: 12px 14px; overflow-x: auto;
  font-family: var(--font-mono); font-size: 12.5px; line-height: 1.55; color: var(--fg);
}
```

- **Botón de copia**: en `.code-block-header`, cambia brevemente a `Copiado` con ícono check `--success` (`aria-live="polite"`).
- **Código inline**: `background: var(--surface-kbd); color: var(--code-fg); padding: 1px 6px; border-radius: 4px; font-family: var(--font-mono); font-size: 0.9em;`.
- **Bloques informativos**: reutilizar `.alert` de [alertas-notificaciones.md](../05-superposiciones-feedback/alertas-notificaciones.md).
