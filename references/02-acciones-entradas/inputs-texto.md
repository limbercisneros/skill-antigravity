# Inputs de Texto

Usa exclusivamente los tokens definidos en [colores-temas.md](../01-fundamentos/colores-temas.md).

## 1. Campos de una línea y áreas de texto autoajustables

```css
.input,
.textarea {
  width: 100%;
  padding: 8px 12px;
  background: var(--card);
  border: 1px solid var(--border-control);
  border-radius: var(--radius-control);
  color: var(--fg);
  font-size: 13.5px;
  line-height: 1.45;
  outline: none;
  transition: border-color var(--dur-fast) var(--ease-ui),
              box-shadow var(--dur-fast) var(--ease-ui);
}
.input::placeholder, .textarea::placeholder { color: var(--fg-subtle); }
.input:hover:not(:disabled), .textarea:hover:not(:disabled) { border-color: var(--border-strong); }
.input:focus-visible, .textarea:focus-visible { border-color: var(--accent-hover); box-shadow: 0 0 0 3px var(--accent-ring); }
.input[aria-invalid="true"], .textarea[aria-invalid="true"] { border-color: var(--danger); }
.input:disabled, .textarea:disabled { opacity: 0.45; cursor: not-allowed; }
.textarea--auto { field-sizing: content; min-height: 72px; max-height: 240px; resize: vertical; }
```

- **Composer de doble marco** (chat / comandos): contenedor `.composer-shell` (`padding: 4px; border-radius: 20px; border: 1px solid var(--border); background: var(--bg);`) + caja interna `.composer-inner` (`background: var(--surface-elevated); border: 1px solid var(--border-card); border-radius: var(--radius-composer); padding: 12px 14px 10px;`).
- **Input numérico hero** (flujos rápidos): transparente sin caja, `font-size: 27px`, `font-variant-numeric: tabular-nums`, línea inferior `1px solid var(--border-control)` (`2px solid var(--danger)` en error).

## 2. Prefijos, sufijos, contraseñas con visor y contador

```css
.input-group {
  display: flex;
  align-items: center;
  background: var(--card);
  border: 1px solid var(--border-control);
  border-radius: var(--radius-control);
  overflow: hidden;
  transition: border-color var(--dur-fast) var(--ease-ui), box-shadow var(--dur-fast) var(--ease-ui);
}
.input-group:focus-within { border-color: var(--accent-hover); box-shadow: 0 0 0 3px var(--accent-ring); }
.input-group .input { border: none; box-shadow: none; background: transparent; flex: 1; min-width: 0; }
.input-affix { padding: 0 10px; font-size: 12.5px; color: var(--fg-muted); background: var(--surface-elevated); align-self: stretch; display: inline-flex; align-items: center; }
.char-counter { font-size: 11.5px; color: var(--fg-subtle); font-variant-numeric: tabular-nums; text-align: right; }
.char-counter--limit { color: var(--warning); }
.char-counter--over { color: var(--danger); }
```

- **Contraseña con visor**: usar `.input-group` + botón `.btn-icon` a la derecha que alterna `type="password" | "text"`, con `aria-label="Mostrar contraseña"` / `"Ocultar contraseña"` y `aria-pressed`.

## 3. Barra de búsqueda

```css
.search-pill {
  height: 32px;
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 0 12px;
  background: var(--surface-control);
  border: 1px solid var(--border);
  border-radius: var(--radius-pill);
  color: var(--fg-muted);
  font-size: 13px;
}
.search-pill:focus-within { border-color: var(--accent-hover); box-shadow: 0 0 0 3px var(--accent-ring); }
.search-pill input { width: 100%; border: none; background: transparent; color: var(--fg); outline: none; font: inherit; }
.search-pill input::placeholder { color: var(--fg-subtle); }
```

## 4. Campos enmascarados y código de verificación (OTP)

- **Teléfono / moneda / documento**: aplicar máscara solo visual en el input manteniendo valor limpio al enviar; prefijo de moneda o país en `.input-affix`; alinear montos con `tabular-nums`.
- **Código de verificación (OTP / 2FA)**: 6 casillas `40px × 44px` (`gap: 8px`), texto centrado `18px` peso `600`, `--font-mono`, `tabular-nums`, `inputmode="numeric"`, `autocomplete="one-time-code"`, avance/retroceso automático y soporte de pegado completo.
