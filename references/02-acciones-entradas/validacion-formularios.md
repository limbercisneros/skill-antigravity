# Validación y Formularios

Usa los tokens de [colores-temas.md](../01-fundamentos/colores-temas.md) y reglas de redacción de [voz-microcopy.md](../01-fundamentos/voz-microcopy.md).

## 1. Disposición de campos y etiquetas

```css
.field { display: flex; flex-direction: column; gap: 6px; }
.field-label { font-size: 13px; font-weight: 500; color: var(--fg-strong); }
.field-optional { font-size: 12px; font-weight: 400; color: var(--fg-muted); margin-left: 4px; }
.field-hint { font-size: 12px; color: var(--fg-muted); }
.field-error { font-size: 12px; font-weight: 500; color: var(--danger); }
```

- **Una sola columna** por defecto para escaneabilidad; usar 2 columnas solo en pares lógicos cortos (ej. `Nombre` / `Apellido`, `Ciudad` / `Código postal`).
- **Obligatorios vs opcionales**: si la mayoría son obligatorios, marcar los opcionales con `(opcional)` en `--fg-muted`; evitar llenar la pantalla de asteriscos rojos.
- **Asociación accesible**: `for`/`id` en `<label>`, `aria-describedby` hacia `.field-hint` / `.field-error`, y `aria-invalid="true"` en error.

## 2. Formularios multipaso (`stepper`)

- Indicador superior de pasos con número (`tabular-nums`), estado completado (`--success` con check), actual (`--accent`) y pendiente (`--surface-control`).
- Permitir volver atrás sin perder datos ingresados. Botones fijos abajo: `Atrás` (secundario) a la izquierda, `Siguiente` / `Finalizar` (primario) a la derecha.

## 3. Cuándo validar y resumen de errores

- **Tiempo real (`onBlur` / `onChange` tras primer intento)**: no mostrar errores en rojo antes de que el usuario interactúe o envíe.
- **Al enviar (`onSubmit`)**: validar todo el formulario, enfocar el primer campo con error y, si hay 3 o más errores, mostrar un `.alert.alert--danger` superior listándolos con enlaces que enfoquen cada campo.

## 4. Autoguardado y cambios sin guardar

- **Autoguardado**: indicador discreto en cabecera (`Guardando…` → `Guardado hace 2 s`, `--fg-muted`, `role="status"`). En fallo, mostrar `--warning` / `--danger` con botón `Reintentar`.
- **Cambios sin guardar**: barra fija inferior con `Tienes cambios sin guardar` + `Descartar` (ghost) + `Guardar cambios` (primario). Al intentar salir de la vista, pedir confirmación mediante modal.
