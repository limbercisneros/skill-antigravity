# Navegación Global

Usa exclusivamente los tokens definidos en [colores-temas.md](../01-fundamentos/colores-temas.md). **No improvises** estructuras distintas para la cabecera del sidebar, el botón de colapso, los encabezados de sección ni el selector de tema.

## 1. Barra superior (`navbar`)

- Altura `48px–52px`, fondo `--bg`, separador inferior `1px solid var(--border-divider)`, `position: sticky; top: 0; z-index: var(--z-header);`.
- Izquierda: disparador de menú móvil (`aria-label="Abrir menú"`) o control para reabrir el sidebar si en escritorio se oculta por completo; opcionalmente selector de espacio de trabajo cuando no viva en el sidebar.
- Centro/derecha: `.search-pill` (o disparador de paleta `Ctrl+K`), notificaciones, selector de tema compacto (ver [selectores-opciones.md](../02-acciones-entradas/selectores-opciones.md)) y avatar.
- Controles deshabilitados (ej. flecha adelante sin historial): `opacity: 0.35`.

## 2. Barra lateral (`sidebar`)

- **Dimensiones y superficie**: ancho expandido `236px` (`228px–248px`), fondo `--sidebar`, **sin borde vertical pesado** contra `--bg`. Colapsable de forma obligatoria a riel de íconos `56px` con tooltips (`z-index: var(--z-tooltip)`).
- **Orden vertical obligatorio**:
  1. **Cabecera del sidebar** (`.sidebar-header`): identidad de marca a la izquierda + botón de colapso a la derecha.
  2. **Controles globales opcionales**: `.search-pill` y/o CTA global `.btn-outlined` con `.kbd-chip` (solo si el producto los requiere).
  3. **Área de navegación scrollable** (`flex: 1; overflow-y: auto;`): enlaces **siempre** agrupados bajo encabezados de sección (`.nav-section-label`).
  4. **Pie fijo opcional** (`margin-top: auto; border-top: 1px solid var(--border-divider);`): perfil de usuario, acceso a ajustes o fila de tema (`.theme-row`).

### 2.1 Cabecera del sidebar (`.sidebar-header`) — obligatoria

Todo sidebar **debe** abrir con una sola fila horizontal limpia y equilibrada:

- **Distribución**: `display: flex; align-items: center; justify-content: space-between; gap: 8px; height: 48px–52px; padding: 0 12px 0 16px; flex-shrink: 0;`. Mismo fondo `--sidebar`, sin borde inferior pesado ni cajas anidadas.
- **Lado izquierdo (`.sidebar-brand`)**: únicamente el **isotipo/logo** compacto (`20px–24px`, `flex-shrink: 0`, monocromático en `--fg` o marca oficial adaptativa) seguido del **nombre de la aplicación** (`15px–16px`, peso `600`, `--fg`, alineado verticalmente al centro, en una sola línea truncable con `ellipsis`).
- **Lado derecho (`.sidebar-collapse-btn` — *collapse toggle / menu fold*)**: **obligatorio en todo sidebar**.
  - Botón solo-ícono cuadrado (`32px × 32px`, `border-radius: var(--radius-sm)`), fondo transparente y color `--fg-secondary` en reposo; en `:hover` fondo `--surface-hover` y color `--fg`; en `:focus-visible` `outline: 2px solid var(--accent-hover); outline-offset: 2px;`.
  - **Forma del ícono**: lineal monocromático (`18px`, `stroke-width: 1.6px–1.75px`, `currentColor`) compuesto por **líneas horizontales apiladas alineadas a la izquierda junto a un chevrón lateral direccional** (`<` apuntando a la izquierda cuando el sidebar está expandido para contraerlo; `>` apuntando a la derecha cuando está colapsado para expandirlo).
  - **Accesibilidad**: `type="button"`, `aria-controls="sidebar-nav"`, `aria-expanded="true|false"` y `aria-label` dinámico (`"Contraer barra lateral"` / `"Expandir barra lateral"`). Al estar colapsado, mostrar tooltip al hover/foco.
- **Prohibido en `.sidebar-header`**: añadir subtítulos, versiones, badges decorativos, avatares, selectores de tema, buscadores ni botones secundarios adicionales.
- **Estado colapsado (`.sidebar.is-collapsed`)**: oculta el nombre de la marca y las etiquetas de texto; deja el botón `collapse toggle` centrado en la parte superior del riel (`56px`) para poder reabrir el sidebar en cualquier momento.

### 2.2 Encabezados de sección (`.nav-section-label` — *section label / nav group header*) — obligatorios

Todo conjunto de enlaces dentro de un sidebar **debe** agruparse bajo una etiqueta de sección:

- **Estructura semántica**: cada bloque se envuelve en `<div class="nav-group" role="group" aria-labelledby="id-seccion">` con un encabezado no interactivo (`<span>` o `<h3>`) enlazado mediante `id`.
- **Estilo visual**: texto corto en **mayúsculas** (`text-transform: uppercase`), tamaño `10.5px–11px`, peso `600`, `letter-spacing: 0.06em–0.07em`, tono tenue `--fg-subtle`, `line-height: 1.2`, `padding: 0 10px`, `margin-bottom: 6px`, `user-select: none`.
- **Separación**: `margin-top: 20px` (`--space-5`) entre grupos consecutivos; `8px` (`--space-2`) para el primer grupo.
- **Estado colapsado**: el texto de la etiqueta se oculta y cada cambio de grupo se indica mediante una línea divisoria horizontal discreta (`1px solid var(--border-divider)`, `margin: 12px 10px`) para conservar la jerarquía.
- **Prohibido**: renderizar una lista plana de enlaces sin encabezados de sección o convertir la etiqueta en un botón sin patrón de acordeón explícito.

### 2.3 HTML y CSS base del sidebar

```html
<aside id="app-sidebar" class="sidebar" aria-label="Navegación lateral">
  <div class="sidebar-header">
    <a class="sidebar-brand" href="/">
      <span class="sidebar-logo" aria-hidden="true"><!-- Isotipo SVG --></span>
      <span class="sidebar-title">Nombre de la app</span>
    </a>
    <button
      type="button"
      class="sidebar-collapse-btn"
      aria-controls="sidebar-nav"
      aria-expanded="true"
      aria-label="Contraer barra lateral"
    >
      <!-- Ícono lineal: líneas horizontales + chevrón (< abierto / > colapsado) -->
    </button>
  </div>

  <nav id="sidebar-nav" class="sidebar-nav">
    <div class="nav-group" role="group" aria-labelledby="grp-principal">
      <div id="grp-principal" class="nav-section-label">Nombre de sección</div>
      <button type="button" class="nav-item active" aria-current="page">
        <!-- Ícono outline 16px -->
        <span>Enlace activo</span>
      </button>
      <button type="button" class="nav-item">
        <!-- Ícono outline 16px -->
        <span>Segundo enlace</span>
      </button>
    </div>
  </nav>
</aside>
```

```css
.sidebar {
  width: 236px;
  flex-shrink: 0;
  display: flex;
  flex-direction: column;
  height: 100dvh;
  background: var(--sidebar);
  transition: width var(--dur-mid) var(--ease-ui);
}

.sidebar-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 8px;
  height: 52px;
  padding: 0 12px 0 16px;
  flex-shrink: 0;
}

.sidebar-brand {
  display: inline-flex;
  align-items: center;
  gap: 10px;
  min-width: 0;
  color: var(--fg);
  text-decoration: none;
  border-radius: var(--radius-sm);
}
.sidebar-brand:focus-visible { outline: 2px solid var(--accent-hover); outline-offset: 2px; }

.sidebar-logo {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 22px;
  height: 22px;
  flex-shrink: 0;
  color: var(--fg);
}

.sidebar-title {
  font-size: 15.5px;
  font-weight: 600;
  letter-spacing: -0.015em;
  line-height: 1.2;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.sidebar-collapse-btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 32px;
  height: 32px;
  flex-shrink: 0;
  border: none;
  border-radius: var(--radius-sm);
  background: transparent;
  color: var(--fg-secondary);
  cursor: pointer;
  transition: background var(--dur-fast) var(--ease-ui), color var(--dur-fast) var(--ease-ui);
}
.sidebar-collapse-btn:hover { background: var(--surface-hover); color: var(--fg); }
.sidebar-collapse-btn:focus-visible { outline: 2px solid var(--accent-hover); outline-offset: 2px; }

.sidebar-nav {
  flex: 1;
  min-height: 0;
  overflow-y: auto;
  padding: 8px 10px 12px;
}

.nav-group + .nav-group { margin-top: 20px; }

.nav-section-label {
  padding: 0 10px;
  margin-bottom: 6px;
  font-size: 10.5px;
  font-weight: 600;
  letter-spacing: 0.06em;
  line-height: 1.2;
  text-transform: uppercase;
  color: var(--fg-subtle);
  user-select: none;
}

.nav-item {
  height: 30px; width: 100%; display: flex; align-items: center; gap: 10px;
  padding: 0 10px; border: none; border-radius: var(--radius-sm);
  background: transparent; color: var(--fg-secondary); font-size: 13px; font-weight: 500;
  text-align: left; cursor: pointer; user-select: none;
  transition: background var(--dur-fast) var(--ease-ui), color var(--dur-fast) var(--ease-ui);
}
.nav-item:hover:not(.active):not(:disabled) { background: var(--surface-hover); color: var(--fg); }
.nav-item.active, .nav-item[aria-current="page"] { background: var(--surface-active); color: var(--fg); }
.nav-item:focus-visible { outline: 2px solid var(--accent-hover); outline-offset: -2px; }

/* Estado colapsado (riel de íconos) */
.sidebar.is-collapsed { width: 56px; }
.sidebar.is-collapsed .sidebar-header { justify-content: center; padding: 0; }
.sidebar.is-collapsed .sidebar-brand,
.sidebar.is-collapsed .nav-section-label,
.sidebar.is-collapsed .nav-item > span { display: none; }
.sidebar.is-collapsed .nav-group + .nav-group {
  margin-top: 12px;
  padding-top: 12px;
  border-top: 1px solid var(--border-divider);
}
.sidebar.is-collapsed .nav-item { justify-content: center; padding: 0; }
```

## 3. Navegación móvil (barra inferior y menú desplegable)

- **Barra inferior móvil**: `position: fixed; bottom: max(16px, env(safe-area-inset-bottom)); z-index: var(--z-nav);`, máximo 4–5 destinos clave, fondo `--surface-overlay` con `--blur-overlay`. Para versión pill con drag táctil ver [pastilla-deslizante.md](../pastilla-deslizante.md).
- **Menú móvil (drawer izquierdo)**: abre desde botón hamburguesa (`aria-label="Abrir menú"`), reutiliza exactamente el mismo sidebar (incluyendo `.sidebar-header` con su botón de cierre/colapso y los `.nav-section-label`) sobre `--backdrop`; cierra con `Esc`, clic fuera o al navegar.

## 4. Megamenús y selector de cuenta / espacio de trabajo

- **Megamenú**: superficie `--surface-elevated`, borde `1px solid var(--border-strong)`, `--shadow-popover`, grilla de 2–3 columnas con título `11px` `--fg-subtle`, ícono outline + etiqueta + descripción breve por enlace.
- **Selector de workspace / cuenta**: botón con avatar/ícono + nombre truncado + chevron; abre `.popover-menu` con lista de workspaces (check en el activo), `Crear espacio` y `Cerrar sesión` (`--danger`).
