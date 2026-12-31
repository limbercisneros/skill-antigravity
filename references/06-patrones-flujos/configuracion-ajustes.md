# Configuración y Ajustes

Patrón de referencia estilo **Antigravity Desktop (Settings)**. Usa los tokens de [colores-temas.md](../01-fundamentos/colores-temas.md).

## 1. Estructura de 2 columnas

- **Sidebar (`236px`, `--sidebar`)**: cabecera obligatoria `[isotipo + nombre] —— [collapse toggle / menu fold]` → controles globales opcionales (`.search-pill`) → secciones obligatorias con encabezado en `uppercase` y tono tenue `--fg-subtle` (`.nav-section-label`) → ítem activo con `--surface-active` → pie de perfil fijo abajo. Ver [navegacion-global.md](../03-navegacion-estructura/navegacion-global.md).
- **Panel principal (`--bg`)**: columna acotada (`max-width: 680px`), título/subtítulo superior, grupos `.section-title` + `.group-card` con filas `.group-row` (izquierda: título + descripción; derecha: control único `.toggle`, `.select-pill`, `.segmented-pill` o botones `--pill`).

## 2. Secciones estándar

- **Perfil**: avatar editable (`64px`), nombre, correo, zona horaria y guardado.
- **Apariencia e idioma**: tema mediante el selector obligatorio `.theme-row` + cápsula de 3 íconos outline en orden fijo **Sistema (monitor) · Claro (sol) · Oscuro (luna)** (ver [selectores-opciones.md](../02-acciones-entradas/selectores-opciones.md)); idioma, densidad o tamaño de fuente (`.select-pill`).
- **Notificaciones**: matriz limpia de `.toggle` por canal (app, correo, escritorio) y evento.
- **Seguridad**: contraseña, 2FA, sesiones activas (lista con botón `Revocar`), dispositivos.
- **Miembros y roles**: tabla `.data-table` con rol (`.select-pill`), invitaciones pendientes (`.badge--warning`) y botón `Invitar miembro`.
- **Integraciones y claves API**: cards/filas con estado (`.badge--success` / `.badge--neutral`), clave oculta en `--font-mono` (`••••`), copiar y revocar.
- **Facturación**: plan actual, uso con `.progress-track` / donut gauge, método de pago e historial de facturas descargables.
- **Zona de peligro**: tarjeta separada al final con borde `1px solid var(--danger-border)`, acciones `.btn-danger` (`Eliminar cuenta / proyecto`) que siempre abren modal de confirmación explícita.
