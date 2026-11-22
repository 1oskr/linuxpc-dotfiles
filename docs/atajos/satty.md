# Atajos de Satty

Satty `0.22.0` está instalado mediante el paquete oficial `satty 0.22.0-1`
en `/usr/bin/satty`. La configuración activa
[`config.toml`](../../.config/satty/config.toml) solo define `wl-copy` como
comando de copia y desactiva las notificaciones. No define atajos
personalizados, ruta de salida ni herramienta inicial.

Este documento distingue los atajos internos de Satty del atajo global de
Hyprland que inicia el flujo de captura. Las combinaciones se contrastaron con
la documentación instalada en `/usr/share/doc/satty/README.md`; no se ejecutó
Satty ni se realizaron capturas.

## Leyenda

| Tecla | Significado |
|---|---|
| `CTRL` | Tecla Control. |
| `ALT` | Tecla Alt. |
| `SHIFT` | Tecla Mayús. |
| `ENTER` | Confirmar o ejecutar una acción contextual. |
| `ESC` | Cancelar, salir o ejecutar una acción contextual. |
| `XF86…` | Tecla multimedia del teclado. |

## Atajos esenciales

| Atajo | Función | Origen | Contexto | Estado | Observaciones |
|---|---|---|---|---|---|
| `SUPER + SHIFT + X` | Iniciar captura con anotaciones | Hyprland | Global | Configurado; pendiente | Ejecuta `satty-region`. |
| `P` / `C` / `B` | Puntero, recorte o pincel | Satty | Interfaz de anotación | Declarado | Son las teclas predeterminadas de herramienta. |
| `T` | Insertar texto | Satty | Interfaz de anotación | Declarado | Cambia al editor de texto. |
| `CTRL + Z` / `CTRL + Y` | Deshacer / rehacer | Satty | Interfaz de anotación | Declarado | No probado interactivamente. |
| `CTRL + C` | Copiar imagen o texto | Satty | Lienzo o editor de texto | Declarado | El resultado depende del foco. |
| `CTRL + SHIFT + S` | Guardar mediante diálogo | Satty | Interfaz principal | Declarado | No requiere `output-filename` previo. |
| `ENTER` / `ESC` | Acción configurada | Satty | Herramienta o interfaz activa | Declarado | Puede estar absorbido por la herramienta actual. |

## Atajo global y flujo de captura

En [`binds.lua`](../../.config/hypr/modules/binds.lua), Hyprland registra:

| Atajo | Función | Acción | Estado | Observaciones |
|---|---|---|---|---|
| `SUPER + SHIFT + X` | Capturar y anotar una región | `~/.local/bin/satty-region` | Configurado; pendiente | Es un atajo global de Hyprland, no de Satty. |

El script [`satty-region`](../../.local/bin/satty-region) ejecuta el flujo:

```text
slurp → grim → satty → wl-copy
```

`slurp` obtiene la geometría, `grim` captura la región, Satty recibe la imagen
por stdin y `wl-copy` se utiliza cuando Satty copia el resultado. El script no
establece `output-filename`, `initial-tool` ni una acción de salida adicional.

## Selección de herramientas

| Atajo | Herramienta | Origen | Contexto | Estado | Observaciones |
|---|---|---|---|---|---|
| `P` | Puntero | Satty | Lienzo | Declarado | Valor predeterminado de Satty 0.22.0. |
| `C` | Recorte | Satty | Lienzo | Declarado | `ESC` restablece el recorte durante su edición. |
| `B` | Pincel | Satty | Lienzo | Declarado | No hay herramienta inicial configurada. |
| `I` | Línea | Satty | Lienzo | Declarado | `SHIFT` ajusta a pasos de 15°. |
| `Z` | Flecha | Satty | Lienzo | Declarado | `SHIFT` ajusta a pasos de 15°. |
| `R` | Rectángulo | Satty | Lienzo | Declarado | `ALT` centra; `SHIFT` fuerza proporciones uniformes. |
| `E` | Elipse | Satty | Lienzo | Declarado | `ALT` centra; `SHIFT` fuerza proporciones uniformes. |
| `T` | Texto | Satty | Lienzo | Declarado | Activa el editor de texto. |
| `M` | Marcador numerado | Satty | Lienzo | Declarado | `ALT` añade un anillo adicional. |
| `U` | Desenfoque | Satty | Lienzo | Declarado | `ALT` centra; `SHIFT` mantiene proporciones. |
| `G` | Resaltado | Satty | Lienzo | Declarado | `CTRL` cambia entre bloque y trazo libre. |

La configuración activa no contiene una sección `[keybinds]`; por tanto, estas
son las combinaciones predeterminadas documentadas para Satty 0.22.0.

## Dibujo, formas y propiedades

| Modificador | Función | Contexto | Estado | Observaciones |
|---|---|---|---|---|
| `SHIFT` | Ajustar líneas y flechas a 15° | Línea o flecha | Declarado | Se mantiene mientras se dibuja. |
| `ALT` | Centrar la figura en el origen | Rectángulo, elipse, desenfoque o resaltado | Declarado | Puede combinarse con `SHIFT`. |
| `SHIFT` | Mantener ancho y alto uniformes | Rectángulo, elipse o resaltado | Declarado | Produce cuadrado o círculo cuando corresponde. |
| `CTRL` | Cambiar modo de resaltado | Resaltado | Declarado | Alterna bloque y trazo libre. |
| `SHIFT` | Trazar segmentos rectos | Resaltado libre | Declarado | Usa alineación de 15°. |

## Inserción y edición de texto

| Atajo | Función | Contexto | Estado | Observaciones |
|---|---|---|---|---|
| `SHIFT + ENTER` | Insertar salto de línea | Editor de texto | Declarado | Aceptar el texto se realiza con `ENTER`. |
| `CTRL + LEFT/RIGHT` | Saltar por palabras | Editor de texto | Declarado | Navegación del buffer de texto. |
| `CTRL + BACKSPACE/DELETE` | Eliminar palabras | Editor de texto | Declarado | Solo afecta al texto enfocado. |
| `HOME` / `END` | Ir al inicio o final de línea | Editor de texto | Declarado | `CTRL` amplía el movimiento al buffer completo. |
| `CTRL + HOME/END` | Ir al inicio o final del buffer | Editor de texto | Declarado | No es navegación de ventanas. |
| `UP/DOWN` | Cambiar de línea | Editor de texto | Declarado | Depende del foco del editor. |
| `SHIFT` combinado | Seleccionar texto | Editor de texto | Declarado | Incluye selección por caracteres o palabras. |
| `CTRL + A` | Seleccionar todo el texto | Editor de texto | Declarado | No selecciona objetos del lienzo. |
| `CTRL + C` | Copiar texto seleccionado | Editor de texto | Declarado | Usa el portapapeles mediante la integración GTK. |
| `CTRL + X` | Cortar texto seleccionado | Editor de texto | Declarado | No es la copia de la imagen completa. |
| `CTRL + V` | Pegar texto | Editor de texto | Declarado | No se probó con el portapapeles. |
| `CTRL + ALT + ARROW` | Mover el texto | Texto seleccionado | Declarado | `SHIFT` añade ajuste fino. |
| `ALT` | Cambiar efecto visual del texto | Editor de texto | Declarado; experimental | Cicla varios estilos de contraste y sombra. |

## Selección y manipulación de objetos

| Atajo | Función | Contexto | Estado | Observaciones |
|---|---|---|---|---|
| `ENTER` | Confirmar recorte o aceptar texto | Recorte o editor de texto | Declarado | La herramienta activa puede absorberlo. |
| `ESC` | Restablecer recorte o descartar texto | Recorte o editor de texto | Declarado | En la interfaz general ejecuta la acción de salida configurada. |
| `DELETE` | Limpiar o restablecer | Lienzo | Declarado; experimental | Puede eliminar el estado de anotación; no se probó. |
| `CTRL + ALT + ARROW` | Mover texto | Objeto de texto | Declarado | `CTRL + ALT + SHIFT` permite ajustes finos. |

## Deshacer y rehacer

| Atajo | Función | Origen | Estado | Observaciones |
|---|---|---|---|---|
| `CTRL + Z` | Deshacer | Satty | Declarado | No probado. |
| `CTRL + Y` | Rehacer | Satty | Declarado | No probado. |

## Zoom y navegación

| Atajo o control | Función | Origen | Estado | Observaciones |
|---|---|---|---|---|
| `CTRL + RUEDA` | Acercar o alejar | Satty | Declarado | Disponible desde Satty 0.22.0. |
| `ALT + LEFT/RIGHT/UP/DOWN` | Desplazar el lienzo | Satty | Declarado | También puede hacerse con el botón central. |
| `RUEDA CENTRAL` | Desplazar el lienzo | Satty | Declarado | Control de mouse. |
| `PINCH` | Zoom con touchpad | Satty | Declarado | Depende del dispositivo de entrada. |
| `CTRL + SCROLL` | Zoom con touchpad | Satty | Declarado | Gesto de dos dedos. |
| `SCROLL` | Desplazar con touchpad | Satty | Declarado | Gesto de dos dedos. |

## Colores y tamaños

| Atajo o control | Función | Contexto | Estado | Observaciones |
|---|---|---|---|---|
| `1` … `9`, `0` | Seleccionar color de la paleta | Paleta | Declarado | Selecciona el color correspondiente. |
| `UP/DOWN` | Cambiar tamaño en pasos de 0.1 | Control de tamaño | Declarado | El tamaño mínimo y máximo pertenecen a Satty. |
| `SHIFT + UP/DOWN` | Cambiar tamaño en pasos de 0.01 | Control de tamaño | Declarado | Ajuste fino. |
| `CTRL + UP/DOWN` | Cambiar tamaño en pasos de 1.0 | Control de tamaño | Declarado | Ajuste amplio. |
| `PAGE UP/PAGE DOWN` | Cambiar tamaño en pasos de 1.0 | Control de tamaño | Declarado | Alternativa de teclado. |
| `LEFT/RIGHT CLICK` | Ir al mínimo o máximo | Control de tamaño | Declarado | Control de mouse. |

## Copiar, guardar y exportar

| Atajo | Función | Origen | Contexto | Estado | Observaciones |
|---|---|---|---|---|---|
| `ENTER` | Copiar al portapapeles por defecto | Satty | Interfaz principal | Declarado | Puede quedar enmascarado por una herramienta activa. |
| `CTRL + C` | Copiar la imagen | Satty | Lienzo | Declarado | Usa `wl-copy` en la configuración de LinuxPC. |
| `CTRL + C` | Copiar texto | Satty | Editor de texto | Declarado | La acción depende del foco. |
| `CTRL + S` | Guardar en archivo configurado | Satty | Interfaz principal | Declarado; funcionamiento pendiente | No hay `output-filename` en la configuración activa. |
| `CTRL + SHIFT + S` | Guardar mediante diálogo | Satty | Interfaz principal | Declarado | Permite elegir el archivo de salida. |
| `CTRL + ALT + C` | Copiar la ruta del último archivo guardado | Satty | Tras guardar un archivo | Declarado | Requiere que exista un guardado previo. |
| `ESC` | Salir por defecto | Satty | Interfaz principal | Declarado | La configuración activa no redefine esta acción. |

## Configuración y personalizaciones

- `wl-copy` es el comando de copia configurado y también se pasa explícitamente
  desde `satty-region`.
- Las notificaciones están desactivadas mediante `disable-notifications = true`
  y `--disable-notifications`.
- No se establece `output-filename`.
- No se define una herramienta inicial con `initial-tool`.
- No existe una sección `[keybinds]` personalizada.
- No se definen acciones personalizadas para `ENTER`, `ESC` o clic derecho.

## Diferencias respecto de Hyprshot

- **Hyprshot** captura directamente regiones, ventanas o monitores y puede
  copiar o guardar el resultado.
- **Satty** recibe una imagen y permite anotarla, recortarla, copiarla o
  guardarla.
- **Hyprland** invoca el flujo de Satty mediante `SUPER + SHIFT + X`.

El inventario completo de los binds de captura permanece en
[Atajos de Hyprland](hyprland.md#capturas-y-grabación).

## Conflictos y limitaciones de verificación

### Comprobado

- `SUPER + SHIFT + X` es global de Hyprland y no pertenece a Satty.
- Satty depende de `slurp`, `grim` y `wl-copy` en el flujo LinuxPC.
- `CTRL + C` cambia de función según el foco del lienzo o del editor de texto.
- La configuración activa no crea atajos personalizados.
- No hay ruta de salida predefinida para `CTRL + S`.

### Pendiente o no probado

- No se inició Satty ni se realizó una captura.
- No se verificó interactivamente ninguna combinación.
- No se comprobó el comportamiento exacto de `ENTER`, `ESC` o `DELETE` con cada
  herramienta.
- No se consultó ni modificó el portapapeles.
- No se verificó si el compositor altera el foco o la decoración de la ventana.

## Referencias

- [Atajos de Hyprland](hyprland.md).
- [Documentación técnica de Arch Linux](../05-arch-linux.md#capturas).
- [`config.toml`](../../.config/satty/config.toml).
- [`satty-region`](../../.local/bin/satty-region).
- [`binds.lua`](../../.config/hypr/modules/binds.lua).
- Documentación instalada: `/usr/share/doc/satty/README.md`.
