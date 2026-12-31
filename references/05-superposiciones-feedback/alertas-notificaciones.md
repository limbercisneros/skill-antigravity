# Alertas y Notificaciones

Usa exclusivamente los tokens definidos en [colores-temas.md](../01-fundamentos/colores-temas.md).

## 1. Alertas en línea (`callouts`) y banners globales

```css
.alert {
  display: flex; align-items: flex-start; gap: 10px; padding: 12px 14px;
  border-radius: var(--radius-control); border: 1px solid var(--border);
  font-size: 13px; line-height: 1.45; color: var(--fg);
}
.alert--info    { background: var(--info-soft);    border-color: var(--info-border); }
.alert--success { background: var(--success-soft); border-color: var(--success-border); }
.alert--warning { background: var(--warning-soft); border-color: var(--warning-border); }
.alert--danger  { background: var(--danger-soft);  border-color: var(--danger-border); }
.alert--purple  { background: var(--purple-soft);  border-color: var(--purple-border); }
```

- Ícono lateral en color semántico (`--info`, `--success`, `--warning`, `--danger`, `--purple`), texto principal en `--fg`.
- **Banner global**: ancho completo encima de la navbar, `border-radius: 0`, una línea breve + acción opcional + cierre `×` (si es descartable).

## 2. Notificaciones flotantes (`toasts`) y opción deshacer

```css
.toast-stack {
  position: fixed; right: 20px; bottom: max(20px, env(safe-area-inset-bottom));
  z-index: var(--z-toast); display: flex; flex-direction: column; gap: 8px;
  max-width: min(360px, calc(100vw - 32px));
}
.toast {
  display: flex; align-items: center; gap: 10px; padding: 10px 14px;
  background: var(--surface-elevated); border: 1px solid var(--border-strong);
  border-radius: var(--radius-control); box-shadow: var(--shadow-popover);
  color: var(--fg); font-size: 13px;
}
.toast--success { border-color: var(--success-border); }
.toast--warning { border-color: var(--warning-border); }
.toast--danger  { border-color: var(--danger-border); }
.toast--info    { border-color: var(--info-border); }
```

- Auto-cierre en `4s–5s` (pausar al pasar cursor o foco); errores críticos permanecen hasta descartarse.
- **Con deshacer**: incluir botón `.btn-ghost --sm` (`Deshacer`) durante `5s–8s`. Usar `role="status"` (`role="alert"` en errores).

## 3. Centro de notificaciones y sincronización en vivo

- **Centro**: `.popover-menu` o drawer derecho (`360px`), filtros `Todas | No leídas`, acción `Marcar todas como leídas`, indicador de no leída con punto `8px` en `--accent`.
- **Sincronización en vivo**: chip discreto con punto de estado (`--success` conectado, `--warning` reconectando, `--danger` sin conexión, `--info` sincronizando).
