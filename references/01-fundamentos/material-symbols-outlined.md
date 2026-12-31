# Material Symbols Outlined (Colección Local)

Librería oficial de **Google Fonts Icons** descargada localmente en esta skill: **variante Outlined** (`FILL=0`, `wght=400`, `GRAD=0`, `opsz=24`, `24px`, `viewBox="0 -960 960 960"`).

- **Fuente oficial**: <https://fonts.google.com/icons>
- **Metadatos**: `https://fonts.google.com/metadata/icons?key=material_symbols&incomplete=true`
- **Patrón de descarga**: `https://fonts.gstatic.com/s/i/short-term/release/materialsymbolsoutlined/{nombre}/default/24px.svg`
- **Compatibilidad de tema**: cada SVG incluye `fill="currentColor"` en el elemento raíz `<svg>` para heredar automáticamente `--fg-secondary`, `--fg`, `--fg-subtle` y colores semánticos en `[data-theme="dark"]` y `[data-theme="light"]`.

> **Diferencia clave frente a Lucide / Heroicons**: *Material Symbols Outlined* son glifos vectoriales trazados como **contorno relleno (`fill`)**, no como líneas (`stroke`). Ajustá su tamaño con `width` / `height` y su color con `color` (heredado vía `fill="currentColor"`). No les apliques `stroke-width` ni `fill="none"`.

## 1. Estructura de archivos en la skill

| Ruta | Contenido | Tamaño |
| :--- | :--- | :--- |
| `resources/icons/material-symbols-outlined/` | **3,949 SVG** oficiales canónicos (`24px`, `currentColor`). | ~1.94 MB |
| `resources/icons/legacy-extra/` | **30 SVG** legacy con glifo único que aún sirve el CDN pero no figuran como oficiales en metadatos. | ~14 KB |
| `resources/icons/material-symbols-outlined-index.json` | Índice completo con `codepoint`, `categories`, `tags`, `popularity`, los 259 alias exactos y los 41 íconos no disponibles. | ~4.1 MB |
| `resources/icons/catalogo/README.md` | Catálogo navegable dividido en **17 archivos por categoría** (< 200 líneas c/u). | Índice |
| `scripts/buscar-icono.py` | CLI para buscar por nombre, tag o categoría, imprimir el SVG o copiarlo a un proyecto. | Helper |
| [catalogo-iconos-no-disponibles.md](./catalogo-iconos-no-disponibles.md) | Explicación de los **330 nombres legacy** fuera del catálogo oficial (41 HTTP 404, 30 extras, 259 alias exactos). | Referencia |

## 2. Resumen de cobertura

- **3,949 / 3,949** íconos oficiales descargados (**0 errores**).
- **259** alias legacy (*Material Icons*) cuya ruta SVG es idéntica byte a byte a un ícono canónico ya incluido (ej. `access_alarm` → `alarm`, `access_time` → `schedule`, `warning_amber` → `warning`).
- **30** íconos legacy-extra con glifo único preservados aparte en `resources/icons/legacy-extra/` (ej. `auto_awesome`, `expand_more`, `expand_less`, `insights`).
- **41** íconos que **no existen** en *Material Symbols Outlined* (`HTTP 404`), documentados uno por uno con su equivalente en [catalogo-iconos-no-disponibles.md](./catalogo-iconos-no-disponibles.md).

## 3. Cómo buscar y usar íconos

Usá el script incluido para encontrar íconos sin cargar el índice JSON completo en contexto:

```bash
# Buscar por nombre o tag
python scripts/buscar-icono.py settings
python scripts/buscar-icono.py menu_open --svg

# Filtrar por categoría
python scripts/buscar-icono.py chart --cat "Business" --limit 10

# Copiar un SVG a tu proyecto
python scripts/buscar-icono.py dark_mode --copy ./public/icons/

# Consultar también íconos no disponibles / legacy
python scripts/buscar-icono.py info_outline --incluir-faltantes
```

### Integración inline SVG (recomendada)

Pegá el contenido del archivo `.svg` directamente en el HTML/JSX para heredar `currentColor` y respetar ambos temas sin peticiones de red:

```html
<svg class="ui-icon" xmlns="http://www.w3.org/2000/svg" height="16" width="16" viewBox="0 -960 960 960" fill="currentColor" aria-hidden="true">
  <path d="..."/>
</svg>
```

```css
.ui-icon {
  display: inline-block;
  width: 16px;
  height: 16px;
  flex-shrink: 0;
  color: currentColor;
  vertical-align: middle;
}
```

### Alternativa vía Google Fonts (variable font)

Si el proyecto prefiere cargar la fuente variable en lugar de incrustar SVG individuales:

```html
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:opsz,wght,FILL,GRAD@20..48,100..700,0..1,-50..200" />
```

```css
.material-symbols-outlined {
  font-variation-settings: 'FILL' 0, 'wght' 400, 'GRAD' 0, 'opsz' 24;
  font-size: 16px;
  line-height: 1;
}
```

> **Regla del sistema**: mantené `FILL: 0` en toda la interfaz para no mezclar íconos rellenos y outline dentro de la misma barra o menú.

## 4. Mapeo para patrones obligatorios y UI frecuente

Todos los íconos de esta tabla existen en `resources/icons/material-symbols-outlined/`:

| Patrón / Acción | Ícono canónico | Notas |
| :--- | :--- | :--- |
| **Colapsar sidebar (expandido → contraer)** | `menu_open` | Líneas horizontales + chevrón `<` (patrón obligatorio). |
| **Expandir sidebar (colapsado → abrir)** | `menu_open` (espejado `scaleX(-1)`) o `menu` | O alternativamente `left_panel_close` / `left_panel_open`. |
| **Selector de tema — Sistema** | `monitor` | Orden fijo: 1.º en la cápsula de tema. |
| **Selector de tema — Claro** | `light_mode` | Orden fijo: 2.º en la cápsula de tema. |
| **Selector de tema — Oscuro** | `dark_mode` | Orden fijo: 3.º en la cápsula de tema. |
| **Buscar / Cerrar / Confirmar** | `search` · `close` · `check` | Acciones base. |
| **Flechas y desplegables** | `chevron_left` · `chevron_right` · `keyboard_arrow_down` · `keyboard_arrow_up` | `expand_more`/`expand_less` son legacy (usar `keyboard_arrow_*`). |
| **Estados semánticos** | `check_circle` (`--success`) · `error` (`--danger`) · `warning` (`--warning`) · `info` (`--info`) · `wand_stars` / `star_shine` (`--purple`) | No usar `info_outline` (no existe) ni `auto_awesome` (legacy-extra). |
| **Acciones CRUD** | `add` · `edit` · `delete` · `content_copy` · `download` · `upload` · `refresh` | Homogéneos en `16px`. |
| **Cuenta y seguridad** | `account_circle` · `login` · `logout` · `lock` · `shield` · `verified_user` · `visibility` · `visibility_off` | Auth y perfil. |
| **Navegación y datos** | `home` · `dashboard` · `settings` · `tune` · `notifications` · `calendar_today` · `schedule` · `analytics` · `folder` · `description` | Usar `analytics` en lugar de `insights`/`assessment`. |
| **Más opciones / filtros** | `more_vert` · `more_horiz` · `filter_list` · `sort` · `open_in_new` · `link` · `attach_file` | Toolbars y tablas. |

## 5. Reglas de accesibilidad

- Íconos decorativos junto a texto: añadir `aria-hidden="true"`.
- Botones solo-ícono: incluir siempre `aria-label` descriptivo y `title`/tooltip al hover o foco.
- Respeta los tamaños de [iconografia-ilustracion.md](./iconografia-ilustracion.md) (`14px`, `16px`, `18px`, `32px–40px` en empty states).

## 6. Navegar por categorías

Consultá el índice completo de los 3,949 íconos en [resources/icons/catalogo/README.md](../../resources/icons/catalogo/README.md).
