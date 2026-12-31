# Subida de Archivos

Usa exclusivamente los tokens definidos en [colores-temas.md](../01-fundamentos/colores-temas.md).

## 1. Zona de arrastrar y soltar (`dropzone`)

```css
.dropzone {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 8px;
  padding: 28px 20px;
  text-align: center;
  background: var(--card);
  border: 1.5px dashed var(--border-strong);
  border-radius: var(--radius-group);
  color: var(--fg-muted);
  cursor: pointer;
  transition: border-color var(--dur-fast) var(--ease-ui),
              background var(--dur-fast) var(--ease-ui);
}
.dropzone:hover,
.dropzone.is-dragover {
  border-color: var(--accent-hover);
  background: var(--accent-soft);
  color: var(--fg);
}
.dropzone.has-error {
  border-color: var(--danger);
  background: var(--danger-soft);
}
.dropzone:focus-visible { outline: 2px solid var(--accent-hover); outline-offset: 2px; }
```

- Mostrar siempre tipos permitidos y peso máximo antes de elegir archivo (ej. `PNG, JPG o PDF · Máx. 10 MB`).

## 2. Carga múltiple, vistas previas y estados por archivo

- **Lista de archivos**: usar `.group-card` con una fila por archivo:
  - Izquierda: miniatura `40px × 40px` (`object-fit: cover`, `--radius-sm`) o ícono outline de tipo de archivo.
  - Centro: nombre (`.truncate`), peso (`tabular-nums`, `--fg-muted`) y `.progress-track` durante subida.
  - Derecha: porcentaje `tabular-nums`, botón cancelar (`×`) mientras sube, botón reintentar (`.btn-ghost --sm`) si falla, o ícono check `--success` al completar.
- **Validación**: validar extensión/MIME y tamaño **antes** de iniciar carga; mostrar `.field-error` claro por archivo rechazado (ej. `Supera el límite de 10 MB.`).
- **Limpieza**: liberar `URL.createObjectURL` al quitar una vista previa.
