# Autenticación y Seguridad

Patrones de flujo construidos con los tokens de [colores-temas.md](../01-fundamentos/colores-temas.md) y componentes de entrada/validación existentes.

## 1. Inicio de sesión, registro y recuperación de contraseña

- Contenedor centrado sobre `--bg`: `.card` (`max-width: 420px`, `padding: 28px`, `border: 1px solid var(--border-card)`).
- Orden limpio: logotipo → título `h2` → acceso con proveedores externos (`.btn-outlined --block` + divisor `o continúa con`) → campos `.field`/`.input` → `.btn-primary` full-width → enlace secundario (`.inline-link`).
- **Registro**: incluir medidor visual de fuerza de contraseña (`.progress-track` con `--danger`/`--warning`/`--success`) y requisitos explícitos en texto breve.
- **Recuperación**: mensaje neutro que no revele si el correo existe (`Si el correo está registrado, enviamos un enlace.`).

## 2. Verificación en dos pasos (2FA) y proveedores externos

- **2FA / OTP**: 6 casillas numéricas (`--font-mono`, `tabular-nums`, ver [inputs-texto.md](../02-acciones-entradas/inputs-texto.md)) + botón `Reenviar código` con cuenta regresiva + enlace a código de respaldo.
- **Proveedores (OAuth / SSO)**: botones consistentes en altura y borde, ícono oficial de proveedor a la izquierda, sin saturar con colores ajenos al sistema.

## 3. Bloqueo por inactividad y acceso restringido

- **Bloqueo**: modal no descartable (`Escape` bloqueado) que oculta contenido sensible detrás de `--backdrop` con blur y permite desbloquear o cerrar sesión.
- **Acceso restringido / sin permisos**: `.state-panel` con ícono de candado outline (`36px`), explicación del permiso faltante y CTA `Solicitar acceso` o `Cambiar de cuenta`.
