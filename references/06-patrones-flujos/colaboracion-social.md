# Colaboración y Social

Usa exclusivamente los tokens definidos en [colores-temas.md](../01-fundamentos/colores-temas.md).

## 1. Hilos de comentarios, menciones y reacciones

- **Hilo**: avatar `28px` + autor (`--fg` peso `600`) + hora relativa (`--fg-muted`, `tabular-nums`) + cuerpo (`13.5px`). Respuestas anidadas con sangría `24px` y guía vertical `1px solid var(--border-divider)`.
- **Menciones (`@usuario`)**: resaltar inline con `--accent-soft` y `--link`, `border-radius: 4px; padding: 0 4px;`. Autocompletado en `.popover-menu` al escribir `@`.
- **Reacciones**: chips pill compactos (`border: 1px solid var(--border)`), contador `tabular-nums`, reacción propia en `--accent-soft` + `--accent-border`.

## 2. Presencia en línea y grupos de avatares

- **Presencia**: punto `8px` en esquina inferior derecha del avatar con borde `2px solid var(--bg)`: `--success` (en línea), `--warning` (ausente), `--neutral` (desconectado).
- **Grupos de avatares (`avatar stack`)**: superposición negativa `margin-left: -8px`, borde `2px solid var(--bg)`, chip final `+N` en `--surface-control` (`tabular-nums`).

## 3. Historial de cambios y compartir con permisos

- **Historial de cambios**: reutilizar timeline de [listas-colecciones.md](../04-contenedores-datos/listas-colecciones.md); diffs de texto con fondo `--success-soft` (añadido) y `--danger-soft` (eliminado).
- **Modal compartir**: `.input-group` con enlace copiable, selector de visibilidad (`Privado | Equipo | Público`), lista de miembros con `.select-pill` de rol (`Lector | Editor | Admin`) y `Quitar acceso` (`--danger`).
