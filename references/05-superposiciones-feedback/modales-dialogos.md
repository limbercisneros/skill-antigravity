# Modales y Diálogos

Usa exclusivamente los tokens definidos en [colores-temas.md](../01-fundamentos/colores-temas.md).

## 1. Modal centrado estándar

```css
.modal-backdrop {
  position: fixed; inset: 0; z-index: var(--z-modal);
  display: grid; place-items: center; padding: 16px;
  background: var(--backdrop); backdrop-filter: var(--blur-modal); -webkit-backdrop-filter: var(--blur-modal);
}
.modal-panel {
  width: min(100%, 480px); max-height: 90dvh; display: flex; flex-direction: column;
  background: var(--card); border: 1px solid var(--border-strong);
  border-radius: var(--radius-modal); box-shadow: var(--shadow-modal); overflow: hidden;
}
.modal-header { display: flex; align-items: center; justify-content: space-between; gap: 12px; padding: 16px 20px; border-bottom: 1px solid var(--border-divider); }
.modal-title { margin: 0; font-size: 16px; font-weight: 600; color: var(--fg); }
.modal-body { padding: 20px; overflow-y: auto; font-size: 13.5px; color: var(--fg-secondary); }
.modal-footer { display: flex; justify-content: flex-end; gap: 8px; padding: 14px 20px; border-top: 1px solid var(--border-divider); }
```

## 2. Variantes de modal y paneles deslizables (`drawers`)

- **Confirmación / acción destructiva**: título explícito + consecuencia en una oración + `Cancelar` (secundario) y acción específica (`.btn-danger` si es irreversible). En acciones críticas (ej. eliminar cuenta), pedir confirmación escribiendo el nombre del recurso.
- **Pantalla completa en móvil (`< 640px`)**: `width: 100%; height: 100dvh; max-height: 100dvh; border-radius: 0;`.
- **Asistente (`wizard`) dentro de modal**: añadir indicador de pasos en cabecera y botones `Atrás` / `Siguiente` en footer.
- **Drawer lateral**: `position: fixed; top: 0; right: 0; bottom: 0; width: min(100vw, 420px); background: var(--sidebar); border-left: 1px solid var(--border-strong); box-shadow: var(--shadow-modal); z-index: var(--z-drawer);` (izquierdo para menú móvil).
- **Drawer inferior (`bottom sheet` móvil)**: `border-radius: var(--radius-modal) var(--radius-modal) 0 0;`, asa superior `36px × 4px` en `--border-strong`, `padding-bottom: max(16px, env(safe-area-inset-bottom))`.

## 3. Bloqueo de desplazamiento y foco (obligatorio)

- Aplicar `role="dialog"`, `aria-modal="true"`, `aria-labelledby` y `aria-describedby`.
- Bloquear scroll del `body` mientras esté abierto; capturar el foco (*focus trap*) con `Tab`/`Shift+Tab`.
- Cerrar con `Esc` y devolver el foco al disparador al cerrarse. Clic en backdrop solo cierra si no hay cambios sin guardar.
