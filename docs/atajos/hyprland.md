# Atajos de Hyprland

Este inventario documenta los atajos de Hyprland. Los registros anteriores se
confirmaron mediante `hyprctl -j binds`; el atajo OCR apareció una sola vez en
la sesión observada. Los atajos relativos `SUPER + A` y `SUPER + D` se añadieron
después y se probaron interactivamente con workspaces dinámicos.

Hyprland los expone mediante el dispatcher `__lua`; por ello la acción real se
identifica en [`binds.lua`](../../.config/hypr/modules/binds.lua) y en los
scripts que invoca, no en el nombre del dispatcher.

**Estado de las filas:** `Registrado` conserva la observación histórica de la
sesión y la acción identificada en Lua. `Configurado` identifica una acción
presente en Lua y validada mediante `hyprland --verify-config`, sin prueba en
sesión. `Probado` significa que la documentación deja constancia de una prueba
funcional individual; `pendiente` indica que esa prueba no está registrada.

## Aplicaciones y lanzadores

| Atajo | Función | Acción | Estado | Observaciones |
|---|---|---|---|---|
| `SUPER + RETURN` | Abrir Kitty | `kitty` | Registrado; acción identificada; pendiente | Abre la terminal en el workspace actual. |
| `SUPER + E` | Abrir Yazi | `kitty -e yazi` | Registrado; acción identificada; pendiente | Inicia Yazi dentro de Kitty. |
| `SUPER + SPACE` | Abrir aplicaciones | `rofi -show drun` | Registrado; acción identificada; pendiente | Lanza el selector de aplicaciones Rofi. |
| `SUPER + TAB` | Seleccionar ventana | `rofi -show window` | Registrado; apertura probada; selección pendiente | Modo visual de Rofi para ventanas de todos los workspaces. |

## Ventanas y navegación

| Atajo | Función | Acción | Estado | Observaciones |
|---|---|---|---|---|
| `ALT + Q` | Cerrar ventana activa | `hl.dsp.window.close()` | Registrado; acción identificada; pendiente | Opera sobre la ventana activa. |
| `ALT + TAB` | Ventana siguiente | `hl.dsp.window.cycle_next()` | Registrado; acción Lua probada | Cambia el foco entre ventanas independientes del workspace. |
| `ALT + SHIFT + TAB` | Ventana anterior | `hl.dsp.window.cycle_next({ next = false })` | Registrado; acción Lua probada | Devuelve el foco a la ventana anterior. |
| `SUPER + V` | Alternar ventana flotante | `hl.dsp.window.float({ action = "toggle" })` | Registrado; acción identificada; pendiente | Alterna entre mosaico y flotante. |
| `SUPER + mouse:272` | Mover ventana con mouse | `hl.dsp.window.drag()` | Registrado; acción identificada; pendiente | `mouse:272` corresponde al clic izquierdo; requiere mantener `SUPER`. |
| `SUPER + mouse:273` | Redimensionar ventana con mouse | `hl.dsp.window.resize()` | Registrado; acción identificada; pendiente | `mouse:273` corresponde al clic derecho; requiere mantener `SUPER`. |
| `SUPER + LEFT` | Enfocar ventana izquierda | `hl.dsp.focus({ direction = "l" })` | Registrado; acción identificada; pendiente | Navegación direccional. |
| `SUPER + RIGHT` | Enfocar ventana derecha | `hl.dsp.focus({ direction = "r" })` | Registrado; acción identificada; pendiente | Navegación direccional. |
| `SUPER + UP` | Enfocar ventana superior | `hl.dsp.focus({ direction = "u" })` | Registrado; acción identificada; pendiente | Navegación direccional. |
| `SUPER + DOWN` | Enfocar ventana inferior | `hl.dsp.focus({ direction = "d" })` | Registrado; acción identificada; pendiente | Navegación direccional. |
| `SUPER + SHIFT + LEFT` | Mover ventana a la izquierda | `hl.dsp.window.move({ direction = "l" })` | Registrado; acción identificada; pendiente | Mueve la ventana activa. |
| `SUPER + SHIFT + RIGHT` | Mover ventana a la derecha | `hl.dsp.window.move({ direction = "r" })` | Registrado; acción identificada; pendiente | Mueve la ventana activa. |
| `SUPER + SHIFT + UP` | Mover ventana hacia arriba | `hl.dsp.window.move({ direction = "u" })` | Registrado; acción identificada; pendiente | Mueve la ventana activa. |
| `SUPER + SHIFT + DOWN` | Mover ventana hacia abajo | `hl.dsp.window.move({ direction = "d" })` | Registrado; acción identificada; pendiente | Mueve la ventana activa. |

### Navegación actual

`ALT + TAB` y `ALT + SHIFT + TAB` llaman a los dispatchers Lua nativos de
Hyprland 0.56.2. Tras `hyprctl reload config-only`, ambas acciones se probaron
mediante `hyprctl eval` entre dos ventanas independientes del workspace `1`:
avanzar cambió el foco y retroceder lo devolvió. No se simularon pulsaciones
físicas. Dentro de un grupo, `cycle_next` no sustituyó los atajos de pestañas.

`SUPER + TAB` abre el modo `window` de Rofi. La apertura y la capa gráfica de
Rofi se comprobaron; la selección de una ventana de otro workspace queda
pendiente de prueba interactiva. El modo `window` permite seleccionar ventanas
de todos los workspaces, a diferencia de `windowcd`, que limita la lista al
workspace actual según la [documentación de Rofi](https://davatorium.github.io/rofi/current/rofi.1/).

### Antecedente histórico: Snappy Switcher

Antes del cambio, `ALT + TAB` y `ALT + SHIFT + TAB` ejecutaban respectivamente
`snappy-switcher next --mod alt` y `snappy-switcher prev --mod alt`. Su
configuración versionada usaba `mode = overview`, `show_workspace_badge = true`,
`follow_monitor = true` y `sticky_mode = false`; el selector estaba previsto
para recorrer ventanas de otros workspaces en orden MRU. La liberación rápida
de `ALT`, el recorrido entre monitores y el tratamiento de ventanas minimizadas
no se habían probado interactivamente en aquella auditoría.

P1-09 verificó históricamente el servicio de Snappy en la sesión. En una
auditoría posterior no pudo consultarse el bus de usuario; esa limitación no
describe el estado presente. Actualmente el paquete no está instalado, la
unidad figura como `not-found` e inactiva, y `config.ini` y el override dejaron
de estar versionados.

## Workspaces

Los workspaces `1`, `2` y `3` tienen reglas de monitor en
[`workspaces.lua`](../../.config/hypr/modules/workspaces.lua). Las
combinaciones siguientes se generan en un bucle Lua para los nueve workspaces.
`SUPER + A` y `SUPER + D` usan el selector relativo `r`: buscan el workspace
anterior o siguiente en el monitor actual, incluso si está vacío o aún no
existe. Así, la navegación de cada monitor es independiente de los demás; no
recorre los monitores físicamente ni se limita a los workspaces `1..9`. Oscar
comprobó la navegación local, incluidos workspaces vacíos, en los tres
monitores después de aplicar la nueva distribución.

| Atajo | Función | Acción | Estado | Observaciones |
|---|---|---|---|---|
| `SUPER + A` | Workspace anterior | `hl.dsp.focus({ workspace = "r-1" })` | Probado interactivamente tras la reasignación | Navegación relativa en el monitor actual. |
| `SUPER + D` | Workspace siguiente | `hl.dsp.focus({ workspace = "r+1" })` | Probado interactivamente tras la reasignación | Navegación relativa en el monitor actual; ya no alterna WordReference. |
| `SUPER + 1` | Ir al workspace 1 | `hl.dsp.focus({ workspace = 1 })` | Probado interactivamente | El workspace 1 está asociado a `HDMI-A-1`. |
| `SUPER + 2` | Ir al workspace 2 | `hl.dsp.focus({ workspace = 2 })` | Probado interactivamente | El workspace 2 está asociado a `DP-2`. |
| `SUPER + 3` | Ir al workspace 3 | `hl.dsp.focus({ workspace = 3 })` | Probado interactivamente | El workspace 3 está asociado a `DP-1`. |
| `SUPER + 4` | Ir al workspace 4 | `hl.dsp.focus({ workspace = 4 })` | Registrado; acción identificada; pendiente | Sin regla de monitor declarada. |
| `SUPER + 5` | Ir al workspace 5 | `hl.dsp.focus({ workspace = 5 })` | Registrado; acción identificada; pendiente | Sin regla de monitor declarada. |
| `SUPER + 6` | Ir al workspace 6 | `hl.dsp.focus({ workspace = 6 })` | Registrado; acción identificada; pendiente | Sin regla de monitor declarada. |
| `SUPER + 7` | Ir al workspace 7 | `hl.dsp.focus({ workspace = 7 })` | Registrado; acción identificada; pendiente | Sin regla de monitor declarada. |
| `SUPER + 8` | Ir al workspace 8 | `hl.dsp.focus({ workspace = 8 })` | Registrado; acción identificada; pendiente | Sin regla de monitor declarada. |
| `SUPER + 9` | Ir al workspace 9 | `hl.dsp.focus({ workspace = 9 })` | Registrado; acción identificada; pendiente | Sin regla de monitor declarada. |
| `SUPER + SHIFT + 1` | Mover ventana al workspace 1 | `hl.dsp.window.move({ workspace = 1, follow = true })` | Registrado; acción identificada; pendiente | Sigue la ventana al workspace de destino. |
| `SUPER + SHIFT + 2` | Mover ventana al workspace 2 | `hl.dsp.window.move({ workspace = 2, follow = true })` | Registrado; acción identificada; pendiente | Sigue la ventana al workspace de destino. |
| `SUPER + SHIFT + 3` | Mover ventana al workspace 3 | `hl.dsp.window.move({ workspace = 3, follow = true })` | Registrado; acción identificada; pendiente | Sigue la ventana al workspace de destino. |
| `SUPER + SHIFT + 4` | Mover ventana al workspace 4 | `hl.dsp.window.move({ workspace = 4, follow = true })` | Registrado; acción identificada; pendiente | Sigue la ventana al workspace de destino. |
| `SUPER + SHIFT + 5` | Mover ventana al workspace 5 | `hl.dsp.window.move({ workspace = 5, follow = true })` | Registrado; acción identificada; pendiente | Sigue la ventana al workspace de destino. |
| `SUPER + SHIFT + 6` | Mover ventana al workspace 6 | `hl.dsp.window.move({ workspace = 6, follow = true })` | Registrado; acción identificada; pendiente | Sigue la ventana al workspace de destino. |
| `SUPER + SHIFT + 7` | Mover ventana al workspace 7 | `hl.dsp.window.move({ workspace = 7, follow = true })` | Registrado; acción identificada; pendiente | Sigue la ventana al workspace de destino. |
| `SUPER + SHIFT + 8` | Mover ventana al workspace 8 | `hl.dsp.window.move({ workspace = 8, follow = true })` | Registrado; acción identificada; pendiente | Sigue la ventana al workspace de destino. |
| `SUPER + SHIFT + 9` | Mover ventana al workspace 9 | `hl.dsp.window.move({ workspace = 9, follow = true })` | Registrado; acción identificada; pendiente | Sigue la ventana al workspace de destino. |

## Grupos de ventanas

| Atajo | Función | Acción | Estado | Observaciones |
|---|---|---|---|---|
| `SUPER + F1` | Crear o deshacer grupo | `hl.dsp.group.toggle()` | Registrado; acción identificada; probado | Se verificó con un grupo real de tres ventanas. |
| `SUPER + ALT + RIGHT` | Pestaña siguiente del grupo | `hl.dsp.group.next()` | Registrado; acción identificada; probado | Requiere un grupo activo. |
| `SUPER + ALT + LEFT` | Pestaña anterior del grupo | `hl.dsp.group.prev()` | Registrado; acción identificada; probado | Requiere un grupo activo. |
| `SUPER + ALT + SHIFT + RIGHT` | Mover pestaña hacia adelante | `hl.dsp.group.move_window()` | Registrado; acción identificada; probado | Reordena la pestaña del grupo activo. |
| `SUPER + ALT + SHIFT + LEFT` | Mover pestaña hacia atrás | `hl.dsp.group.move_window({ forward = false })` | Registrado; acción identificada; probado | Reordena la pestaña del grupo activo. |
| `SUPER + ALT + O` | Sacar ventana del grupo | `hl.dsp.window.move({ out_of_group = true })` | Registrado; acción identificada; probado | Extrae la ventana activa. |
| `SUPER + ALT + L` | Bloquear o desbloquear grupo activo | `hl.dsp.group.lock_active({ action = "toggle" })` | Registrado; acción identificada; probado | Bloqueado impide reinsertar una ventana extraída. |

La prueba funcional y el comportamiento de los grupos están descritos en
[Arch Linux](../05-arch-linux.md#modelo-de-workspaces-y-ventanas).

## Capturas y grabación

| Atajo | Función | Acción | Estado | Observaciones |
|---|---|---|---|---|
| `SUPER + SHIFT + S` | Copiar captura de región | `hyprshot -z -m region --clipboard-only` | Registrado; acción identificada; pendiente | No tiene descripción en Lua; la acción usa Hyprshot y el portapapeles. |
| `SUPER + SHIFT + W` | Copiar captura de ventana | `hyprshot -m window --clipboard-only` | Registrado; acción identificada; pendiente | No tiene descripción en Lua. |
| `SUPER + SHIFT + A` | Copiar captura de monitor | `hyprshot -m output --clipboard-only` | Registrado; acción identificada; pendiente | No tiene descripción en Lua. |
| `SUPER + SHIFT + CTRL + S` | Guardar captura de región | `hyprshot -z -m region -o ~/Imágenes/Screenshots` | Registrado; acción identificada; pendiente | Guarda en `~/Imágenes/Screenshots`. |
| `SUPER + SHIFT + CTRL + W` | Guardar captura de ventana | `hyprshot -m window -o ~/Imágenes/Screenshots` | Registrado; acción identificada; pendiente | Guarda en `~/Imágenes/Screenshots`. |
| `SUPER + SHIFT + X` | Capturar y anotar región | `~/.local/bin/satty-region` | Registrado; acción identificada; pendiente | El script usa `slurp`, `grim`, `satty` y `wl-copy`. |
| `SUPER + ALT + S` | Copiar texto de región | `$HOME/.local/bin/ocr-region` | Registrado; prueba interactiva pendiente | Selecciona con `slurp`, captura con `grim`, reconoce con Tesseract y copia texto no vacío con `wl-copy`. |
| `SUPER + ALT + G` | Iniciar o detener grabación | `$HOME/.local/bin/screen-record-toggle` | Inicio, detención y audio del sistema probados; cancelación pendiente | Selecciona una región con `slurp`, graba video y audio del sink predeterminado mediante su monitor con `wf-recorder` y `pactl`, sin capturar el micrófono; conserva estado temporal en `${XDG_RUNTIME_DIR:-/tmp}/linuxpc-screen-record`. |

## Portapapeles

| Atajo | Función | Acción | Estado | Observaciones |
|---|---|---|---|---|
| `SUPER + C` | Seleccionar y copiar color | `hyprpicker -a` | Registrado; acción identificada; pendiente | Copia al portapapeles el color seleccionado. |
| `SUPER + ALT + SPACE` | Abrir historial del portapapeles | `~/.local/bin/cliphist-rofi` | Registrado; acción identificada; pendiente | El script usa `cliphist`, Rofi y `wl-copy`. |

## Audio y multimedia

| Atajo | Función | Acción | Estado | Observaciones |
|---|---|---|---|---|
| `XF86AudioRaiseVolume` | Subir volumen | `wpctl set-volume -l 1.0 @DEFAULT_AUDIO_SINK@ 5%+` | Registrado; acción identificada; pendiente | Limita el volumen máximo a 1.0. |
| `XF86AudioLowerVolume` | Bajar volumen | `wpctl set-volume @DEFAULT_AUDIO_SINK@ 5%-` | Registrado; acción identificada; pendiente | Ajusta el sink de audio predeterminado. |
| `XF86AudioMute` | Silenciar audio | `wpctl set-mute @DEFAULT_AUDIO_SINK@ toggle` | Registrado; acción identificada; pendiente | Alterna el silenciamiento del sink predeterminado. |
| `XF86AudioPlay` | Reproducir o pausar | `playerctl --player=chromium play-pause` | Registrado; comando verificado por MPRIS | Requiere una sesión multimedia de Chromium. |
| `XF86AudioNext` | Siguiente pista | `playerctl --player=chromium next` | Registrado; comando verificado por MPRIS | Requiere que la página publique la acción. |
| `XF86AudioPrev` | Pista anterior | `playerctl --player=chromium previous` | Registrado; comando verificado por MPRIS | Requiere que la página publique la acción. |
| `XF86AudioStop` | Detener reproducción | `playerctl --player=chromium stop` | Registrado; comando verificado por MPRIS | Requiere una sesión multimedia de Chromium. |

Se confirmó el registro de las cuatro teclas en Hyprland tras recargar y
la recepción de los comandos en una página multimedia de prueba de Chromium.

## Apariencia y utilidades

| Atajo | Función | Acción | Estado | Observaciones |
|---|---|---|---|---|
| `SUPER + ALT + C` | Abrir LinuxPC Settings | `$HOME/.local/bin/linuxpc-settings` | Probado satisfactoriamente por Oscar | La regla para `org.linuxpc.Settings` abre la ventana flotante, centrada y enfocada en `DP-2`, conservando su tamaño. |

Los selectores de wallpaper, luz cálida, tema y escala no tienen atajos
globales propios; se abren desde LinuxPC Settings en el lanzador de aplicaciones.

La prueba de Hyprsunset se conserva en [Arch Linux](../05-arch-linux.md#hyprsunset).

## Sesión y sistema

| Atajo | Función | Acción | Estado | Observaciones |
|---|---|---|---|---|
| `SUPER + L` | Bloquear sesión | `loginctl lock-session` | Registrado; acción identificada; pendiente | Solicita el bloqueo de la sesión activa. |
| `SUPER + ESCAPE` | Abrir menú de apagado | `~/.local/bin/powermenu` | Registrado; acción identificada; pendiente | Rofi ofrece cerrar sesión, reiniciar o apagar; las dos últimas opciones piden confirmación. |

## Antecedente histórico: WordReference

La integración especial fue retirada. La webapp de Firefox y su lanzador
`.desktop` permanecen disponibles; `SUPER + D` navega ahora al siguiente
workspace del monitor actual. La fila siguiente conserva el comportamiento
anterior y no forma parte de los atajos activos.

| Atajo | Función | Acción | Estado | Observaciones |
|---|---|---|---|---|
| `SUPER + D` | Mostraba u ocultaba WordReference | `~/.local/bin/wordreference-toggle` | Retirado; prueba histórica | Alternaba la webapp entre el workspace `3` y `special:wordreference`; la identidad se resolvía desde el lanzador de Firefox. La ocultación y recuperación se verificaron entonces; el enlace activo, el autostart y la regla fueron retirados. |

La antigua regla flotante, sus dependencias y las limitaciones del lanzador de
Firefox están documentadas en [Arch Linux](../05-arch-linux.md#wordreference).

## Fuente y alcance

- [`binds.lua`](../../.config/hypr/modules/binds.lua) contiene 51 llamadas
  activas `hl.bind`. Dos de ellas están dentro del bucle de workspaces y se
  expanden a 18 registros al cargar la configuración; el total previsto es
  `51 - 2 + 18 = 67`. El recuento no sustituye la comprobación de una sesión.
- [`hyprland.lua`](../../.config/hypr/hyprland.lua) carga el módulo de atajos.
- Los scripts de `~/.local/bin` se resuelven desde la copia activa del usuario;
  esta documentación describe las implementaciones presentes en el árbol de
  trabajo.
