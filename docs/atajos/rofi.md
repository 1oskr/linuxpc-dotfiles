# Atajos de Rofi

## Versión, variante y configuración efectiva

La instalación auditada es **Rofi 2.0.0**, paquete Arch Linux
`rofi 2.0.0-1`. El binario `/usr/bin/rofi` informa `2.0.0-dirty`. El paquete
proporciona `rofi-wayland` y reemplaza el paquete separado con ese nombre; no
hay dos instalaciones paralelas.

La sesión usa Wayland bajo Hyprland. En la auditoría original, Rofi se consultó
con opciones de salida (`-version`, `-dump-config` y `-list-keybindings`), sin
abrir menús. Posteriormente se comprobó la apertura del modo `window` en la
sesión Hyprland.

La configuración activa es `~/.config/rofi/config.rasi`, un enlace a
[`config.rasi`](../../.config/rofi/config.rasi). Habilita los modos:

```text
drun,window,run,ssh
```

También activa iconos, etiquetas en español y el formato de aplicaciones
`{name}`. El tema activo `~/.config/rofi/theme.rasi` es un archivo local no
versionado; los temas versionados están en
 [`.config/rofi/themes`](../../.config/rofi/themes).

No se encontraron reemplazos personalizados `kb-*` ni mapas de mouse en
`config.rasi`. Las opciones específicas de cada menú se pasan desde los
scripts mediante argumentos de línea de comandos.

## Leyenda de teclas

| Notación | Significado |
|---|---|
| `CTRL`, `ALT`, `SHIFT` | Teclas modificadoras. |
| `SUPER` | Tecla Meta/Super gestionada globalmente por Hyprland. |
| `ENTER` / `KP_ENTER` | Aceptar la entrada. |
| `UP`, `DOWN`, `LEFT`, `RIGHT` | Teclas de dirección. |
| `GRAVE` | Tecla de acento grave. |

Los estados **Configurado; pendiente** indican que el atajo aparece en la
configuración efectiva o en la salida de Rofi. No hubo pruebas interactivas.

## Atajos esenciales

| Atajo | Función | Origen | Modo | Estado | Observaciones |
|---|---|---|---|---|---|
| `ENTER` | Aceptar el resultado | Predeterminado | Todos | Configurado; pendiente | También `CTRL + J`, `CTRL + M` y `KP_ENTER`. |
| `ESC` | Cancelar y cerrar | Predeterminado | Todos | Configurado; pendiente | También `CTRL + G` y `CTRL + [` . |
| `UP` / `CTRL + P` | Resultado anterior | Predeterminado | Todos | Configurado; pendiente | |
| `DOWN` / `CTRL + N` | Resultado siguiente | Predeterminado | Todos | Configurado; pendiente | |
| `CTRL + TAB` / `SHIFT + RIGHT` | Modo siguiente | Predeterminado | Multímode | Configurado; pendiente | Cambia entre `drun`, `window`, `run` y `ssh`. |
| `CTRL + SHIFT + TAB` / `SHIFT + LEFT` | Modo anterior | Predeterminado | Multímode | Configurado; pendiente | |
| `CTRL + F` / `RIGHT` | Mover cursor adelante | Predeterminado | Todos | Configurado; pendiente | |
| `CTRL + B` / `LEFT` | Mover cursor atrás | Predeterminado | Todos | Configurado; pendiente | |
| `CTRL + A` / `CTRL + E` | Inicio/final de línea | Predeterminado | Todos | Configurado; pendiente | |
| `CTRL + W` | Borrar palabra anterior | Predeterminado | Todos | Configurado; pendiente | |
| `CTRL + L` | Completar ruta | Predeterminado | `run` | Configurado; pendiente | |

## Apertura, cierre y aceptación

Rofi no tiene un atajo global propio: Hyprland o un script ejecutan el binario.
Una vez abierto, se aplican estas acciones:

| Atajo | Función | Origen | Modo | Estado | Observaciones |
|---|---|---|---|---|---|
| `ENTER` / `CTRL + J` / `CTRL + M` / `KP_ENTER` | Aceptar entrada | Predeterminado | Todos | Configurado; pendiente | El resultado se entrega al modo o script. |
| `SHIFT + ENTER` | Aceptación alternativa | Predeterminado | `run`, `dmenu` | Configurado; pendiente | En `run` puede ejecutar en terminal; en `dmenu` mantiene el menú abierto. |
| `CTRL + ENTER` | Aceptar texto personalizado | Predeterminado | `run`, `ssh`, `dmenu` | Configurado; pendiente | Permite usar el texto introducido como comando o salida. |
| `CTRL + SHIFT + ENTER` | Aceptación personalizada alternativa | Predeterminado | `run`, `ssh`, `dmenu` | Configurado; pendiente | Puede ejecutar el comando en terminal. |
| `ESC` / `CTRL + G` / `CTRL + [` | Cancelar | Predeterminado | Todos | Configurado; pendiente | Los scripts salen sin aplicar cambios cuando Rofi devuelve cancelación. |

## Navegación entre resultados

| Atajo | Función | Origen | Modo | Estado | Observaciones |
|---|---|---|---|---|---|
| `UP` / `CTRL + P` | Subir una fila | Predeterminado | Todos | Configurado; pendiente | |
| `DOWN` / `CTRL + N` | Bajar una fila | Predeterminado | Todos | Configurado; pendiente | |
| `PAGE UP` / `PAGE DOWN` | Página anterior/siguiente | Predeterminado | Todos | Configurado; pendiente | |
| `HOME` / `KP_HOME` | Primer resultado | Predeterminado | Todos | Configurado; pendiente | |
| `END` / `KP_END` | Último resultado | Predeterminado | Todos | Configurado; pendiente | |
| `CTRL + PAGE UP/DOWN` | Columna anterior/siguiente | Predeterminado | Listas multicolumna | Configurado; pendiente | |
| `TAB` / `SHIFT + TAB` | Elemento siguiente/anterior | Predeterminado | Todos | Configurado; pendiente | |
| `CTRL + SPACE` | Copiar resultado al campo de entrada | Predeterminado | Todos | Configurado; pendiente | |

## Búsqueda y edición de texto

| Atajo | Función | Origen | Modo | Estado | Observaciones |
|---|---|---|---|---|---|
| `ALT + B` / `CTRL + LEFT` | Retroceder una palabra | Predeterminado | Todos | Configurado; pendiente | |
| `ALT + F` / `CTRL + RIGHT` | Avanzar una palabra | Predeterminado | Todos | Configurado; pendiente | |
| `CTRL + BACKSPACE` / `CTRL + ALT + H` | Borrar palabra anterior | Predeterminado | Todos | Configurado; pendiente | |
| `CTRL + ALT + D` | Borrar palabra siguiente | Predeterminado | Todos | Configurado; pendiente | |
| `DELETE` / `CTRL + D` | Borrar carácter siguiente | Predeterminado | Todos | Configurado; pendiente | |
| `BACKSPACE` / `SHIFT + BACKSPACE` / `CTRL + H` | Borrar carácter anterior | Predeterminado | Todos | Configurado; pendiente | |
| `CTRL + K` | Borrar hasta el final | Predeterminado | Todos | Configurado; pendiente | |
| `CTRL + U` | Borrar hasta el inicio | Predeterminado | Todos | Configurado; pendiente | |
| `CTRL + V` / `INSERT` | Pegar | Predeterminado | Todos | Configurado; pendiente | |
| `CTRL + SHIFT + V` / `SHIFT + INSERT` | Pegar selección alternativa | Predeterminado | Todos | Configurado; pendiente | |
| `CTRL + C` | Copiar el texto de entrada | Predeterminado | Todos | Configurado; pendiente | No consulta el portapapeles durante esta auditoría. |

## Cambio entre modos

| Atajo | Función | Origen | Modo | Estado | Observaciones |
|---|---|---|---|---|---|
| `CTRL + TAB` / `SHIFT + RIGHT` | Modo siguiente | Predeterminado | `drun`, `window`, `run`, `ssh` | Configurado; pendiente | El orden es el de `config.rasi`. |
| `CTRL + SHIFT + TAB` / `SHIFT + LEFT` | Modo anterior | Predeterminado | `drun`, `window`, `run`, `ssh` | Configurado; pendiente | |
| `CTRL + L` | Completar entrada | Predeterminado | `run` | Configurado; pendiente | No es un cambio de modo; completa rutas. |

`combi` no está habilitado. El modo especial `keys` existe en Rofi para
consultar atajos, pero no está asignado en LinuxPC.

## Historial y filtrado

| Atajo | Función | Origen | Modo | Estado | Observaciones |
|---|---|---|---|---|---|
| `SHIFT + DELETE` | Eliminar una entrada del historial | Predeterminado | `run`, `ssh` | Configurado; pendiente | No se inspeccionó ni modificó el historial. |
| `GRAVE` / `DEAD_GRAVE` | Alternar mayúsculas/minúsculas | Predeterminado | Todos | Configurado; pendiente | |
| `ALT + GRAVE` | Alternar ordenamiento | Predeterminado | Todos | Configurado; pendiente | |
| Escribir texto | Filtrar resultados | Predeterminado | `drun`, `window`, `run`, `ssh`, `dmenu` | Configurado; pendiente | Rofi realiza el filtrado; cada script decide el texto de entrada. |

## Selección y ejecución

| Atajo | Función | Origen | Modo | Estado | Observaciones |
|---|---|---|---|---|---|
| `ENTER` | Ejecutar aplicación, comando o selección | Predeterminado | `drun`, `run`, `ssh`, `dmenu` | Configurado; pendiente | La acción final depende del modo. |
| `SHIFT + ENTER` | Ejecución alternativa | Predeterminado | `run` | Configurado; pendiente | Usa el terminal configurado por Rofi. |
| `CTRL + ENTER` | Ejecutar texto personalizado | Predeterminado | `run`, `ssh` | Configurado; pendiente | |
| `SHIFT + DELETE` | Borrar entrada histórica | Predeterminado | `run`, `ssh` | Configurado; pendiente | Acción sobre historial local de Rofi. |

## Integración con Hyprland

Los binds globales se mantienen documentados en [Hyprland](hyprland.md):

| Atajo global | Función | Acción | Estado | Observaciones |
|---|---|---|---|---|
| `SUPER + SPACE` | Lanzador de aplicaciones | `rofi -show drun` | Registrado; pendiente | Abre inicialmente `drun`. |
| `SUPER + TAB` | Selector visual de ventanas | `rofi -show window` | Registrado; apertura probada; selección pendiente | El modo `window` incluye ventanas de otros workspaces. |
| `SUPER + ALT + SPACE` | Historial del portapapeles | `~/.local/bin/cliphist-rofi` | Registrado; pendiente | Usa `cliphist list`, Rofi `dmenu` y `wl-copy`. |
| `SUPER + ESCAPE` | Menú de apagado | `~/.local/bin/powermenu` | Registrado; pendiente | Cerrar sesión, reiniciar y apagar. |
| `SUPER + ALT + W` | Selector de wallpapers | `~/.local/bin/wallpaper-selector` | Registrado; pendiente | Dos menús `dmenu`; el segundo deshabilita la entrada de texto. |
| `SUPER + ALT + N` | Selector de luz cálida | `~/.local/bin/hyprsunset-selector` | Registrado; pendiente | Selecciona apagado o temperatura. |
| `SUPER + ALT + T` | Selector de tema | `~/.local/bin/theme-selector` | Registrado; pendiente | Selecciona claro u oscuro. |

Rofi no recibe necesariamente todas las teclas `SUPER`: mientras el menú tiene
el foco puede capturarlas, pero la auditoría no permite afirmar si Rofi o
Hyprland recibe `SUPER + 1…9` en una sesión real. Hyprland usa esas teclas para
workspaces.

## Menús personalizados mediante `dmenu`

| Script | Entrada | Opciones específicas | Resultado |
|---|---|---|---|
| `cliphist-rofi` | `cliphist list` | `-display-columns 2`, prompt `Portapapeles` | Decodifica la selección y la entrega a `wl-copy`. |
| `powermenu` | Opciones fijas | `-i`, prompt `Sistema` | Ejecuta `hyprctl dispatch exit`, `systemctl reboot` o `systemctl poweroff`; reinicio/apagado piden confirmación. |
| `wallpaper-selector` | Monitores y archivos de imagen | `-i`, `-show-icons`, `-theme-str`, entrada deshabilitada en el selector de imagen | Modifica `hyprpaper.conf` y aplica wallpapers. |
| `hyprsunset-selector` | Temperaturas fijas | `-i`, prompt `Luz cálida` | Ejecuta `hyprctl hyprsunset`. |
| `theme-selector` | Claro/oscuro | `-i`, prompt `Tema` | Llama a `theme-set`. |
| `bluetooth-selector` | Dispositivos y acciones | `-i`, `-format i`, placeholder personalizado | Gestiona Bluetooth mediante `bluetoothctl`. |
| `wifi-selector` | Redes y acciones | `-i`, `-format i`, placeholder personalizado | Consulta y gestiona Wi-Fi mediante NetworkManager. |
| `cursor-selector` | Temas de cursor | `-i`, prompt `Cursor` | Modifica la configuración del cursor. |

No se ejecutaron estos scripts ni sus acciones posteriores.

## Scripts sin atajo global

No se encontró un bind global de Hyprland para:

- `bluetooth-selector`;
- `wifi-selector`;
- `cursor-selector`.

Son funciones disponibles desde otros mecanismos del entorno, pero no tienen
una combinación global identificada en los archivos revisados.

## Personalizaciones

- No existen reemplazos personalizados `kb-*` en `config.rasi`.
- No existen mapas de mouse personalizados.
- Las personalizaciones se realizan mediante modos, etiquetas, tema y opciones
  de línea de comandos de cada script.
- `~/.config/rofi/theme.rasi` es local y no versionado.
- El selector de wallpapers usa `entry { enabled: false; }`, por lo que no
  permite filtrar escribiendo.

## Posibles conflictos

### Comprobados por configuración

- `SUPER + SPACE` es un bind global de Hyprland que abre Rofi en `drun`; Rofi no
  define un atajo global equivalente.
- `SUPER + 1…9` están asignados por Hyprland a workspaces y también aparecen
  como selección interna predeterminada de Rofi. No se puede afirmar cuál recibe
  la combinación sin una prueba interactiva.
- Los scripts de apagado contienen acciones destructivas, aunque reinicio y
  apagado incluyen confirmación adicional.

### No comprobados

- Prioridad real de Rofi frente a Hyprland para teclas `SUPER`.
- Funcionamiento individual de los atajos.
- Estado real del historial de `run` y `ssh`.
- Compatibilidad funcional de cada menú con Wayland.

## Funciones sin combinación directa

- Abrir directamente los modos `run` o `ssh` desde Hyprland.
- Usar `combi`, que no está habilitado.
- Abrir `keys` como modo de consulta.
- Ejecutar directamente `bluetooth-selector`, `wifi-selector` o
  `cursor-selector` mediante un bind global.
- Personalizar `kb-*`, ya que no existe una configuración local para ello.

## Limitaciones y referencias

- En la auditoría original no se iniciaron menús ni se ejecutaron scripts;
  posteriormente se comprobó la apertura del modo `window` en la sesión.
- No se consultó el contenido del portapapeles.
- En la auditoría original no se modificaron archivos personales ni la
  configuración de Hyprland; el bind `SUPER + TAB` se incorporó después.
- La lista de atajos internos procede de `rofi -list-keybindings` y de la
  configuración efectiva; la selección entre workspaces sigue pendiente de
  prueba interactiva.

Referencias:

- [Documentación oficial de Rofi](https://davatorium.github.io/rofi/current/rofi.1/)
- [Atajos de Rofi](https://davatorium.github.io/rofi/1.7.4/rofi-keys.5/)
- [Modo `dmenu`](https://davatorium.github.io/rofi/current/rofi-dmenu.5/)
- [Atajos de Hyprland](hyprland.md)
- [Arch Linux](../05-arch-linux.md)
- [Índice de atajos](README.md)
