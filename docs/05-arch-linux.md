# Arch Linux

## Rol del sistema

Arch Linux es el sistema operativo principal del equipo.

La selección prevista de paquetes, aplicaciones y dependencias se define en el
[inventario declarativo de Arch Linux](17-inventario-arch.md). El sistema activo
continúa autorizando qué está instalado en el momento de la consulta.

Se utiliza para:

- estudio;
- programación;
- matemáticas;
- administración del sistema;
- personalización;
- documentación;
- mantenimiento del triple arranque.

## Usuario

```text
oscar
```

## Nombre del equipo

```text
arch
```

## Sistema de archivos

Partición principal:

```text
/dev/nvme0n1p8
```

Sistema de archivos:

```text
Btrfs
```

Subvolúmenes principales:

```text
@
@home
@/var/lib/portables
@/var/lib/machines
```

Puntos de montaje:

```text
@     -> /
@home -> /home
```

El esquema completo de subvolúmenes y montajes persistentes está en el
[inventario de configuración del sistema](18-inventario-configuracion-sistema.md).

## Escritorio

Compositor:

```text
Hyprland
```

Configuración principal:

```text
~/.config/hypr/hyprland.lua
```

Módulos:

```text
~/.config/hypr/modules/
```

Archivos principales:

```text
animations.lua
appearance.lua
autostart.lua
binds.lua
input.lua
rules.lua
workspaces.lua
```

Configuración específica del equipo:

```text
~/.config/hypr/machines/linuxpc.lua
```

`hyprland.lua` carga este perfil, que concentra la topología física de
LinuxPC. `modules/monitors.lua` ya no existe.

`machines/linuxpc.lua` declara tres salidas físicas y cuatro perfiles de escala.
Lee el perfil desde `~/.local/state/linuxpc/monitor-scale`; cuando el archivo
no existe, usa `133` y conserva la configuración local de 4/3. El selector
`monitor-scale-selector` abre Rofi y delega el cambio en `monitor-scale-set`.
Este último exige las tres salidas, guarda el estado fuera de Git, recarga
Hyprland y comprueba escala, posiciones, resolución, frecuencia y rotación.
Si falla, restaura el perfil anterior y vuelve a recargar. El archivo de estado
permite recuperar el perfil entre sesiones; esa persistencia tras reiniciar
Hyprland sigue pendiente de comprobación. El selector se abre desde LinuxPC
Settings. Requiere Bash y Rofi; el aplicador usa Bash,
`jq`, `flock` (util-linux), `hyprctl` y utilidades básicas del sistema.

| Perfil | `HDMI-A-1` | `DP-2` | `DP-1` | Estado |
|---|---|---|---|---|
| 100 % | `0x0` | `1080x400` | `3000x500` | Posiciones probadas manualmente por Oscar. |
| 125 % | `0x0` | `864x320` | `2400x400` | Posiciones probadas manualmente por Oscar. |
| 133 % (`4/3`) | `0x0` | `810x300` | `2250x375` | Configuración local actual probada por Oscar. |
| 150 % | `0x0` | `720x267` | `2000x333` | Probado visualmente por Oscar; funciona correctamente. |

Las resoluciones y frecuencias declaradas permanecen fijas en los cuatro
perfiles:

| Salida | Monitor | Modo | Posición | Escala | Transformación |
|---|---|---|---|---:|---:|
| `DP-1` | Samsung LC24RG50 | 1920x1080@143.98 | Según perfil | Según perfil | 0 (normal) |
| `DP-2` | Samsung LS27DG30X | 1920x1080@180 | Según perfil | Según perfil | 0 (normal) |
| `HDMI-A-1` | Samsung S24F350 | 1920x1080@60 | `0x0` | Según perfil | 1 |

La transformación `3` de `HDMI-A-1` corresponde al registro anterior; el perfil
actual declara `transform = 1`.

La sintaxis Lua, `hyprland --verify-config` y pruebas aisladas de los cuatro
perfiles, la cancelación y la reversión pasaron. Oscar confirmó que el selector,
los cambios entre perfiles y la revisión visual de 150 % funcionan en sesión.
Quedan pendientes la persistencia tras reiniciar Hyprland y la continuidad del
cursor. Para volver al perfil de referencia: `monitor-scale-set 133`. Si la
sesión queda inaccesible,
eliminar `~/.local/state/linuxpc/monitor-scale` recupera el perfil `133` en el
siguiente inicio o recarga.

### Modelo de workspaces y ventanas

Los tres workspaces principales están asociados a la topología física:

- workspace `1` → `HDMI-A-1`;
- workspace `2` → `DP-2`;
- workspace `3` → `DP-1`.

`modules/workspaces.lua` declara estas reglas y, al iniciar Hyprland, enfoca el
workspace `2`. `hyprctl workspacerules -j` y `hyprctl workspaces -j` confirmaron
la distribución declarada y efectiva. Oscar comprobó que el workspace `2`
continúa siendo el inicial y que `SUPER + 1/2/3` accede a los monitores
correspondientes.

`SUPER + 1..9` enfoca directamente el workspace indicado y `SUPER + SHIFT +
1..9` mueve la ventana activa al workspace indicado y la sigue.

`SUPER + A` enfoca el workspace anterior con
`hl.dsp.focus({ workspace = "r-1" })`; `SUPER + D` enfoca el siguiente con
`hl.dsp.focus({ workspace = "r+1" })`. El selector relativo `r` busca en el
monitor actual, incluidos workspaces vacíos o aún inexistentes: cada monitor
puede navegar su propia secuencia de workspaces sin cambiar la del otro. Esta
navegación no sigue el orden físico de los monitores ni se limita a los
workspaces `1..9`. Oscar comprobó ambos atajos en los tres monitores, incluida
la navegación hacia workspaces vacíos, tras aplicar la nueva distribución.

La navegación direccional usa `SUPER + LEFT/RIGHT/UP/DOWN` para enfocar la
ventana en esa dirección. `SUPER + SHIFT + LEFT/RIGHT/UP/DOWN` mueve o reordena
la ventana activa direccionalmente.

Atajos añadidos o modificados en `modules/binds.lua`:

- `SUPER + RETURN` abre Kitty.
- `SUPER + C` ejecuta `hyprpicker -a` y copia al portapapeles el color
  seleccionado.

La configuración se verificó con `hyprland --verify-config`, con resultado
correcto.

`modules/rules.lua` ya no asigna workspaces fijos a VS Code, Kitty, ChatGPT ni
Firefox. Las reglas de apariencia y del selector de archivos GTK permanecen.

**Registro histórico de P1-11:** las reglas de aplicaciones colocaban:

- VS Code (`com.microsoft.VSCode`) en workspace `1`;
- ChatGPT en workspace `2`;
- Firefox en workspace `3`.

Kitty no tenía una regla de workspace y estaba previsto que se abriera en el
workspace actual. Se comprobó en runtime la colocación efectiva de VS Code,
ChatGPT y Firefox, coincidiendo con los monitores asociados a esos workspaces.
VS Code usó la clase real `com.microsoft.VSCode` después de cerrarlo y volver a
abrirlo.

`ALT + TAB` enfoca la siguiente ventana mediante
`hl.dsp.window.cycle_next()`; `ALT + SHIFT + TAB` enfoca la anterior con
`hl.dsp.window.cycle_next({ next = false })`. Ambas acciones se probaron entre
dos ventanas independientes y se restauró el foco original. `SUPER + TAB` abre
el modo `window` de Rofi como selector visual; este modo permite seleccionar
ventanas de otros workspaces. La selección entre workspaces sigue pendiente de
prueba interactiva. Véase [Atajos de Hyprland](atajos/hyprland.md).

Los atajos de grupos de ventanas están cargados: `SUPER + F1` alterna el grupo,
`SUPER + ALT + LEFT/RIGHT` cambia de pestaña, sus variantes con `SHIFT`
reordenan la pestaña, `SUPER + ALT + O` extrae la ventana y `SUPER + ALT + L`
alterna el bloqueo del grupo. Se verificó un grupo real de tres ventanas:
`SUPER + F1` lo crea y deshace, `SUPER + ALT + LEFT/RIGHT` cambia de pestaña
y las variantes con `SHIFT` reordenan. `SUPER + ALT + O` extrae una ventana y
`SUPER + ALT + L` bloquea o desbloquea el grupo: bloqueado, impide reinsertar la
ventana extraída; desbloqueado, permite insertarla de nuevo.
`hl.dsp.group.next()` también funcionó directamente.

### Selector de archivos GTK

El selector de archivos de `xdg-desktop-portal-gtk` tiene una regla específica
para la clase `^xdg-desktop-portal-gtk$` en
[`modules/rules.lua`](../.config/hypr/modules/rules.lua). La ventana permanece
flotante, con tamaño inicial de `700 × 650` píxeles y centrada en el monitor
actual. La exportación PDF desde Obsidian se comprobó satisfactoriamente con
escalado fraccionario.

### LinuxPC Settings

`~/.local/bin/linuxpc-settings` abre una ventana GTK4 + Libadwaita con acceso a
siete selectores existentes. Agrupa tema, wallpapers y cursor en **Apariencia**;
escala y luz cálida en **Pantallas**; Wi-Fi y Bluetooth en **Conectividad**.
Cada botón ejecuta el script correspondiente desde `~/.local/bin`, sin asumir
la responsabilidad de aplicar la configuración. El código oculta la ventana
antes de abrir Rofi y la vuelve a presentar al terminar el selector.

El ejecutable versionado está en `.local/bin/linuxpc-settings` y el lanzador
`org.linuxpc.Settings.desktop` en `.local/share/applications/`. Ambos están
enlazados desde sus ubicaciones activas en `~/.local`. Requiere `python`,
`python-gobject`, `gtk4` y `libadwaita`, ya instalados. No mantiene un servicio
ni un proceso en segundo plano una vez cerrada la ventana. La sintaxis, las
siete rutas, el lanzador y la apertura de la ventana durante tres segundos se
validaron. Oscar confirmó la apertura desde Rofi, las tres secciones con siete
opciones, la apertura de los selectores, el regreso a la aplicación y la
recuperación del foco. Se abre desde `rofi -show drun` buscando **LinuxPC
Settings**, o directamente con `~/.local/bin/linuxpc-settings`. Para retirar
solo este acceso gráfico, se pueden quitar los dos enlaces activos de
`~/.local` sin alterar los selectores.

#### Tipografía

`SUPER + ALT + C` abre **LinuxPC Settings**. En **Tipografía → Tamaño de
fuente**, usa los botones **−** y **+** para cambiar el tamaño general en
pasos de 1 pt. El botón de deshacer de esa fila recupera 12 pt y **Aplicar**
guarda el valor entre sesiones. La muestra cambia al editar la familia o el
tamaño. Thunar y Kitty pueden usar el tamaño general o uno
personalizado. Cada fila se puede restablecer por separado, y **Restablecer
escritorio** recupera los valores de fábrica de esta parte del panel.
**Aplicar** guarda la selección.

| Ajuste | Predeterminado | Aplicación |
|---|---|---|
| Familia general | Google Sans Flex 9pt | GTK 3 y GTK 4 mediante GSettings y `settings.ini` |
| Tamaño general | 12 pt | GTK 3 y GTK 4 |
| Thunar | 16 pt | Regla `.thunar` en el CSS de GTK 3. Cerrar y volver a abrir Thunar, incluido su proceso en segundo plano si sigue activo |
| Kitty | Tamaño general | Recarga de configuración en las ventanas abiertas. Si falla, usar `Ctrl+Mayús+F5`. La familia de terminal sigue siendo Google Sans Code |

El panel actualiza su fuente al aplicar. Pavucontrol y Relojes de GNOME
comparten el ajuste GTK. Si una aplicación GTK conserva la fuente anterior,
vuelve a abrirla. Chromium toma su fuente de interfaz de GTK cuando usa
esa integración. Cierra todas sus ventanas y vuelve a abrirlo tras aplicar el
cambio. El tamaño y el zoom de páginas web se ajustan dentro del navegador.
[Integración GTK de Chromium](https://chromium.googlesource.com/chromium/src/+/refs/heads/main/ui/gtk/gtk_ui.cc)

El tamaño en puntos controla el texto. El DPI lógico interviene en la
conversión de puntos a píxeles y la escala de salida de Hyprland afecta a toda
la interfaz de esa pantalla. Este control modifica la fuente GTK y deja el
DPI, la resolución y la escala de salida tal como están. Las aplicaciones Qt,
como VLC, siguen los ajustes de su plataforma o de la aplicación. VS Code,
Obsidian y Discord también tienen sus propios ajustes de interfaz.
[DPI en GTK](https://docs.gtk.org/gtk4/property.Settings.gtk-xft-dpi.html) · [Escalado en Qt](https://doc.qt.io/qt-6/highdpi.html)

Se comprobó con un perfil temporal la apertura del panel en Hyprland, la
vista previa, la aplicación asíncrona, la conservación del CSS ajeno a la
tipografía, la recarga de fuente en una ventana abierta de Kitty y la
persistencia al alternar ambos temas y abrir otro proceso. Las rutas y el flujo de
materialización se describen en [Dotfiles y Git](07-dotfiles-git.md#tipografía).

El 29 de noviembre de 2026 se comprobó que los dos `settings.ini`, GSettings
y la preferencia persistente de LinuxPC guardan 12 pt. Oscar confirmó que
reducir de 16 a 12 pt corrigió el tamaño excesivo en Chromium. El ajuste
conservó el DPI y los modos y escalas de Hyprland.

Los grupos desplegables **Firefox**, **Chromium** y **ChatGPT** tienen su propio botón
**Aplicar**. El botón de restablecimiento de cada fila recupera el valor
personal anterior al primer cambio del panel.

| Grupo | Ajustes y valores personales al integrar el panel |
|---|---|
| Firefox · interfaz | Estilo original. El tamaño personalizado afecta al texto de pestañas, barra de direcciones y menús del navegador. |
| Firefox · páginas | Predeterminado de 16 px y mínimo de 9 px para escritura occidental. El predeterminado afecta a páginas que usan el tamaño del navegador. |
| Chromium · escala | Automática. Un porcentaje fijo cambia el tamaño de pestañas, menús y contenido dentro de Chromium. |
| Chromium · páginas | Predeterminado de 16 px y mínimo de 0 px. El predeterminado afecta a páginas que usan el tamaño del navegador. |
| ChatGPT | Tamaño base de 16 px y código de 16 px. El tamaño base se aplica a la interfaz y al texto que lo hereda. El código cambia en las vistas que usan su preferencia. |

Cierra Firefox por completo antes de aplicar y vuelve a abrirlo después. El
panel muestra el perfil que va a editar. Si hay varios perfiles abiertos,
deja abierto únicamente el que deseas ajustar al identificarlo. El ajuste
de interfaz requiere que Firefox tenga habilitadas sus hojas de estilo de
perfil. Los selectores de interfaz pueden requerir ajustes tras una
actualización de Firefox.

Cierra Chromium por completo antes de pulsar **Aplicar** en su sección. La
escala fija se aplica a Chromium y deja intacta la escala de Hyprland. El
panel muestra el perfil que recibirá los tamaños de página. En Wayland se
verificaron con un perfil temporal el factor de píxel de 1 al elegir 100 %,
la lectura de una fuente web de 13 px y el restablecimiento.
[Escala de dispositivo en Chromium](https://chromium.googlesource.com/chromium/src/+/HEAD/ui/display/display_switches.cc)

Después de aplicar en ChatGPT, cierra la aplicación por completo y vuelve a
abrirla. El texto de las conversaciones carece de un ajuste independiente
verificado. Los controles de Firefox y ChatGPT usan píxeles de fuente y son
independientes del zoom y del escalado.

Se comprobó el panel con perfiles temporales, el cambio visible del tamaño
del contenido web al arrancar Firefox con las preferencias guardadas y la
lectura de los tamaños por el servidor incluido en ChatGPT. Las rutas y los
valores de restablecimiento se describen en [Dotfiles y Git](07-dotfiles-git.md#tipografía).

### Navegadores

- **Firefox** es el navegador principal para universidad, Google Drive, IA
  y navegación general. El 29 de noviembre de 2026 se confirmó que
  `firefox.desktop` sigue asociado a HTTP, HTTPS y HTML. Surfshark es un
  uso previsto. La inspección de los registros de extensiones de Firefox
  no encontró una extensión de Surfshark instalada.
- **Chromium** se conserva para YouTube y YouTube Music y recibe los
  [atajos multimedia de Hyprland](#controles-multimedia).

El 29 de noviembre se midieron simultáneamente cuatro sesiones durante
10,02 s mientras reproducían el mismo título de YouTube. El PSS suma la
memoria proporcional de cada navegador y sus subprocesos. Un 100 % de CPU
equivale a un núcleo lógico.

| Navegador | RAM PSS (MiB) | CPU media |
|---|---:|---:|
| Chromium | 965,92 | 35,33 % |
| Brave | 1.024,92 | 39,52 % |
| Zen | 1.382,78 | 25,85 % |
| Firefox | 1.476,55 | 27,34 % |

La muestra describe las sesiones, pestañas y perfiles abiertos en ese momento.
La resolución del vídeo quedó sin verificar y los datos no constituyen un
benchmark concluyente.

Brave y Zen se descartaron por redundancia. El registro de Pacman confirmó
la retirada de `brave-bin`, `zen-browser-bin` y `dbus-glib`, que había quedado
huérfano tras la prueba. Se verificó la ausencia de `BraveSoftware` y `zen`
en `~/.config/` y `~/.cache/`, y de `brave-bin` y `zen-browser-bin` en
`~/.cache/yay/`. La limpieza anterior reportó aproximadamente 1,84 GiB
recuperados. Los demás paquetes huérfanos quedaron fuera del alcance.

### WordReference

WordReference permanece disponible como webapp independiente de Firefox. Su
lanzador `.desktop` y el perfil que utiliza siguen en la configuración local
del usuario, fuera de los dotfiles reproducibles. La integración especial con
Hyprland fue retirada: ya no hay autostart, regla de ventana, atajo de
alternancia ni script activo. `SUPER + D` ahora navega al siguiente workspace
del monitor actual.

#### Integración anterior (registro histórico)

La regla específica de Hyprland resolvía dinámicamente la identidad del lanzador
de Firefox cuyo nombre es `WordReference` y cuya URL es
`https://www.wordreference.com/`. Con el lanzador comprobado, la clase e
`initialClass` corresponden a `firefox.webapp-7fb1beb5-3bb0-43ba-83d0-0baf22976878`.
La abría flotante, centrada y con un tamaño inicial de `804 × 600` píxeles.
El autostart y la regla utilizaban el mismo resolver; su activación efectiva
quedó pendiente de reconfirmación antes de retirarlos.

`SUPER + D` ejecutaba `.local/bin/wordreference-toggle`. Si WordReference estaba
visible, el script la movía a `special:wordreference` sin enfocar ese workspace;
si estaba oculta, la devolvía al workspace `3` sin cerrar la aplicación ni
perder su contenido. La ocultación y la recuperación fueron verificadas
interactivamente. Si no existía ninguna ventana coincidente, resolvía el
lanzador y lo abría mediante `gtk-launch`.

La integración dependía de Firefox, Hyprland, Bash, `jq` y `gtk-launch`. El
lanzador `.desktop` es generado por Firefox. Su ejecución depende del perfil
personal y de que exista un único lanzador que coincida con el nombre y la URL
esperados. El script estuvo enlazado individualmente desde
`~/.local/bin/wordreference-toggle` al checkout; ese enlace y el script del
repositorio fueron retirados. Existe un
respaldo de la copia anterior en
`~/.local/bin/wordreference-toggle-backup-20261030-154832`.

Antes podía esperarse el inicio automático o usar `SUPER + D` para abrirla y
recuperarla después de ocultarla. Si la webapp deja de estar disponible, debe
comprobarse la existencia del archivo `.desktop`, el perfil personal de Firefox
y que no existan múltiples lanzadores de WordReference.

### Grabación de pantalla

`SUPER + ALT + G` ejecuta `.local/bin/screen-record-toggle`. El script solicita
una región mediante `slurp`, inicia `wf-recorder` y utiliza el mismo atajo para
enviar la señal de detención a la grabación que identifica como propia. Captura
el audio del sistema desde el monitor del sink predeterminado, resuelto con
`pactl get-default-sink`; no captura el micrófono. Los archivos se guardan en
`$(xdg-user-dir VIDEOS)/Screen Recordings`, con fallback a
`~/Videos/Screen Recordings`. El estado temporal se conserva en
`${XDG_RUNTIME_DIR:-/tmp}/linuxpc-screen-record`, con bloqueo mediante `flock`.

Las dependencias directas son Bash, `slurp`, `wf-recorder`, FFmpeg,
`pactl` (`pipewire-pulse`), `xdg-user-dirs`, `util-linux` y `libnotify`. El
script está enlazado individualmente desde
`~/.local/bin/screen-record-toggle` al repositorio.
El inicio, la detención y la captura de audio del sistema se probaron
interactivamente. La cancelación de la selección continúa pendiente de prueba.


### Ciclo de vida de la sesión Hyprland

Hyprland 0.57 inicia `hyprland-session.target` desde su integración nativa
con systemd. El módulo `autostart.lua` conserva las llamadas de inicio en
`hyprland.start` y de parada bloqueante en `hyprland.shutdown`.
`graphical-session.target` representa el grupo systemd de la sesión gráfica.

Matuwall es gestionado por `matuwall.service`, que pertenece a
`hyprland-session.target` y se detiene limpiamente mediante `matuwall --quit`.
`waybar-hover.service` pertenece a `graphical-session.target`.
`xdg-desktop-portal-hyprland.service` es una unidad
proporcionada por el paquete y también pertenece a ese target; no se declara
que este la inicie directamente.

Snappy Switcher ya no está instalado ni activo: Pacman no encuentra sus paquetes
`snappy-switcher` y `snappy-switcher-debug`, y systemd de usuario informa
`LoadState=not-found` y `ActiveState=inactive` para su servicio. Las
verificaciones de P1-09 describen el estado histórico anterior a su retiro.

`lxpolkit`, `hyprsunset`, `hyprpaper` y los dos procesos `wl-paste` permanecen
como procesos iniciados directamente por Hyprland. En la validación final de
P1-09, todos terminaron al cerrar la sesión y no quedaron procesos residuales.

Tras desplegar las unidades versionadas, su habilitación se reconstruye con:

```bash
systemctl --user daemon-reload
systemctl --user enable matuwall.service
systemctl --user enable waybar-hover.service
```

Los enlaces creados en `*.target.wants/` por `enable` son estado generado y no
se versionan.

### Google Drive

Google Drive está integrado y comprobado mediante `rclone`, con el remote
`gdrive:` montado en `~/GoogleDrive` con `--vfs-cache-mode full`. El montaje lo
gestiona `rclone-gdrive.service`, ligado a `hyprland-session.target`. Las
credenciales permanecen en `~/.config/rclone/rclone.conf`, con permisos `600`,
fuera de Git; los servicios no contienen secretos. El contenido se obtiene bajo
demanda y no se sincroniza íntegramente al disco local.

Como excepción, `/mnt/hdd/Carrera y Trabajo/Ing Civil Matemática` se mantiene
sincronizado bidireccionalmente con `gdrive:Ing Civil Matemática` mediante
`rclone-carrera-bisync.service`. `rclone-carrera-bisync.timer` lo ejecuta cada
15 minutos durante la sesión Hyprland. El servicio comprueba que `/mnt/hdd`
esté montado en lectura/escritura y aplica las protecciones de `rclone bisync`
definidas en la unidad versionada.

### Controles multimedia

Sung no está instalado y no tiene integración activa con Hyprland. El checkout
`~/Sung` permanece conservado fuera del repositorio. Los cuatro atajos
multimedia de [`modules/binds.lua`](../.config/hypr/modules/binds.lua)
seleccionan Chromium mediante `playerctl --player=chromium`. Las combinaciones
y acciones se registran en [Atajos de Hyprland](atajos/hyprland.md#audio-y-multimedia).
Chromium debe tener una sesión multimedia MPRIS activa. Las acciones de pista
siguiente y anterior dependen de los controles publicados por la página.

### Waybar

```text
~/.config/waybar/common.jsonc
~/.config/waybar/outputs/HDMI-A-1.jsonc
~/.config/waybar/outputs/DP-1.jsonc
~/.config/waybar/outputs/DP-2.jsonc
~/.config/waybar/style.css
~/.local/bin/waybar-hover
~/.local/bin/waybar-gpu
~/.local/bin/powermenu
```

`common.jsonc` contiene la presentación compartida. Los tres archivos de
`outputs/` son adaptadores específicos de LinuxPC: conservan el identificador
de Waybar y la salida física (`waybar-hdmi`/`HDMI-A-1`, `waybar-dp1`/`DP-1` y
`waybar-dp2`/`DP-2`). `waybar-hover` deriva el adaptador directamente como
`~/.config/waybar/outputs/$monitor.jsonc`; no mantiene una tabla de salida a
archivo.

Cada adaptador incluye la presentación común mediante
`~/.config/waybar/common.jsonc`. Esta arquitectura se validó en HDMI-A-1,
DP-1 y DP-2. El módulo de red abre `wifi-selector` y el de Bluetooth abre
`bluetooth-selector`; ambos selectores se validaron durante P1-12, incluido el
escaneo y el encendido y apagado de Bluetooth.

Waybar utiliza una instancia dinámica gestionada por `waybar-hover`.

Waybar queda deliberadamente fuera del selector global `theme-set`. Su
`style.css` conserva siempre el estilo negro actual, similar a una barra de
menú de macOS; no existen ni se crearán variantes light/dark de Waybar. Esta
es una decisión visual intencional, no una integración pendiente. El ciclo de
vida de `waybar-hover` permanece sin cambios.

Comportamiento comprobado:

- aparece al tocar el borde superior;
- se muestra solo en el monitor donde está el cursor;
- funciona en HDMI-A-1, DP-1 y DP-2;
- funciona sobre ventanas en pantalla completa;
- se destruye al ocultarse para permitir animaciones de entrada y salida;
- `waybar-hover.service` gestiona y reinicia el proceso;
- `waybar-multi` ya no se utiliza.

Funciones principales:

- workspaces y aplicación activa;
- red, audio, CPU, memoria y fecha;
- uso y temperatura de la GPU NVIDIA;
- tooltip con VRAM y consumo eléctrico;
- logo de Arch para abrir el menú de energía.

La integración de `waybar-gpu` conserva `nvidia-smi`. En el sistema real se
verificó la RTX 3060 con `nvidia-open` y `nvidia-utils` 610.57.04; no fue
necesario cambiar la configuración NVIDIA para P1-10.

Diagnóstico:

```bash
pgrep -af 'waybar|waybar-hover'
systemctl --user status waybar-hover.service
journalctl --user -u waybar-hover.service
tail -n 80 /tmp/waybar-HDMI-A-1.log
tail -n 80 /tmp/waybar-DP-1.log
tail -n 80 /tmp/waybar-DP-2.log
```

### Servicios esenciales del escritorio

#### Portapapeles

Los dos procesos `wl-paste` almacenan texto e imágenes en ClipHist mediante
`cliphist-store-meta`, que además registra tipo y timestamp en
`~/.cache/cliphist/meta.tsv`. `SUPER + ALT + SPACE` abre el historial mediante
`cliphist-rofi`. `copysalida` permanece desactivado por defecto para no inundar
el historial. El historial se limpia al iniciar y cerrar la sesión Hyprland,
por lo que su contenido es estado efímero.

#### KDE Connect

El paquete oficial `kdeconnect` forma parte de `packages/arch-official.txt`.
`kdeconnectd.service` inicia el daemon de KDE Connect con
`hyprland-session.target` y lo detiene al parar ese target. El descriptor
D-Bus de usuario dirige `org.kde.kdeconnect` a la misma unidad, que requiere
una sesión gráfica activa. El inicio de sesión solo ejecuta el daemon.
`xdg-desktop-autostart.target` queda inactivo. ClipHist sigue registrando los
tipos de portapapeles que ya observaba.

Oscar verificó texto e imágenes en ambos sentidos entre Arch y macOS y
reconexión automática. También verificó texto en ambos sentidos entre Arch
y el iPhone y el iPad mediante el Mac como puente de Universal Clipboard.
Se observó un fallo inicial hacia el iPad.

Para desplegar desde la raíz del checkout con el paquete instalado:

```bash
mkdir -p "${XDG_DATA_HOME:-$HOME/.local/share}/dbus-1/services"
ln -s "$PWD/.local/share/dbus-1/services/org.kde.kdeconnect.service" \
    "${XDG_DATA_HOME:-$HOME/.local/share}/dbus-1/services/org.kde.kdeconnect.service"
systemctl --user enable "$PWD/.config/systemd/user/kdeconnectd.service"
busctl --user call org.freedesktop.DBus /org/freedesktop/DBus org.freedesktop.DBus ReloadConfig
```

Si el daemon ya estaba activo por D-Bus, detén primero su unidad anterior,
identificada con `busctl --user status org.kde.kdeconnect`, antes de iniciar
`kdeconnectd.service` en la sesión actual con
`systemctl --user start kdeconnectd.service`.

Para revertir, deshabilita y detén `kdeconnectd.service`, retira el enlace del
descriptor D-Bus de usuario y ejecuta de nuevo `ReloadConfig`. El paquete
recupera su activación D-Bus bajo demanda con los emparejamientos existentes.

En la sesión activa se comprobó que tanto el target como la activación
D-Bus arrancan la misma unidad, con un solo proceso, sin ventana y con el
emparejamiento y las preferencias conservados. También se probó la reversión
a la activación D-Bus del paquete y se reaplicó la integración. Queda pendiente
observar un cierre completo de Hyprland.

Tras reiniciar Arch, se observó que KDE Connect arrancó antes de que
`xdg-desktop-portal.service` obtuviera su nombre D-Bus. El primer proceso
registró un error de registro en el portal y el portapapeles volvió a
funcionar tras reiniciar el daemon. `Ignoring clipboard without timestamp`
indica que KDE Connect descartó un clip remoto de conexión con timestamp
ausente o anterior al local. El acceso de KDE Connect al portapapeles en
Wayland usa `KSystemClipboard`, por lo que estos avisos por sí solos no
demuestran la causa del fallo de sincronización.

La unidad solicita el portal principal con `Wants=` y espera su arranque
mediante `After=`. El portal es `Type=dbus` y systemd marca el arranque como
completo cuando se registra `org.freedesktop.portal.Desktop`. `Wants=` permite
que KDE Connect siga disponible si falla el portal. En una prueba con ambos
servicios detenidos, iniciar solo KDE Connect activó primero el portal y el
nuevo daemon quedó activo sin repetir el aviso de registro. El 2 de diciembre
de 2026, Oscar confirmó que la sincronización del portapapeles funcionó tras
reiniciar Arch, sin intervención manual. El journal de ese arranque mostró
que el portal estuvo listo antes de iniciar KDE Connect y que el daemon
arrancó una sola vez, sin avisos de registro en el portal.

Para revertir solo este ajuste de orden, quita `Wants=xdg-desktop-portal.service`
y deja `After=graphical-session.target`. Aplica el cambio con
`systemctl --user daemon-reload`.

#### Capturas

Hyprshot gestiona las capturas. Las dos variantes de región usan `-z`:
`SUPER + SHIFT + S` copia la región al portapapeles y
`SUPER + SHIFT + CTRL + S` la guarda en `~/Imágenes/Screenshots`.
`hyprpicker` es la dependencia que usa
Hyprshot para congelar la pantalla al iniciar la selección. Se comprobó
manualmente que `SUPER + SHIFT + S` congela la imagen durante la selección.
Las capturas de ventana y output mantienen su comportamiento actual, sin `-z`.

#### OCR de región

`SUPER + ALT + S` ejecuta `~/.local/bin/ocr-region`. `slurp` selecciona una
región; `grim` entrega la imagen por tubería a Tesseract con los modelos
`spa+eng`; el texto no vacío se copia con `wl-copy` para pegarlo con `CTRL + V`.
La cancelación, los fallos de captura u OCR y los resultados vacíos no cambian
el portapapeles. El procesamiento es local y no crea archivos temporales.
Depende de `tesseract`, `tesseract-data-spa`, `tesseract-data-eng`, `grim`,
`slurp`, `wl-clipboard` y `libnotify` para avisar de un error. El script del
repositorio se despliega como enlace individual en `~/.local/bin/ocr-region`.
Se verificaron la sintaxis, la carga de Hyprland, el registro único del atajo y
el OCR de una imagen de prueba con texto en ambos idiomas. Con comandos
simulados se verificó que cancelación, salida vacía y fallos conservan el
portapapeles. La selección y el pegado reales mediante el atajo requieren
prueba interactiva.

#### Notificaciones

Mako es el único daemon de notificaciones activo. Su timeout por defecto es de
aproximadamente 5 s y respeta los timeouts explícitos enviados por las
aplicaciones; su estilo también se verificó. Dunst permanece instalado, pero
no se usa ni debe competir por el servicio de notificaciones.

#### Bloqueo e inactividad

`SUPER + L` ejecuta `loginctl lock-session`; Hyprlock se comprobó en HDMI-A-1,
DP-1 y DP-2. Hypridle arranca directamente con Hyprland, bloquea la sesión a
los 1200 s y apaga DPMS a los 1230 s. El apagado y restablecimiento de DPMS se
validaron en los tres monitores. No hay suspensión automática configurada.

### Kitty

```text
~/.config/kitty/kitty.conf
```

Kitty conserva su integración con la shell, excluyendo únicamente sus títulos
automáticos mediante `shell_integration no-title`. En Zsh,
`_kitty_set_dynamic_title` actualiza el título de las ventanas Kitty al nombre
del directorio de trabajo actual. Se observó el título `Kitty linuxpc-dotfiles`
en runtime. La configuración común incluye
`.config/kitty/themes/active.conf`; `theme-set` materializa allí, fuera de Git,
uno de los perfiles versionados `themes/light.conf` o `themes/dark.conf`.
El perfil light usa la paleta oficial Catppuccin Latte.

### Rofi

```text
~/.config/rofi/config.rasi
~/.config/rofi/theme.rasi
```

La versión instalada observada es `2.0.0-dirty`. El tema activo se validó
visualmente con `rofi -show drun`: buscador, lista, selección y layout
funcionan correctamente, sin problemas observados. La estructura nueva
`.config/rofi/themes/{light,dark}.rasi` contiene las fuentes declarativas
versionadas. `theme-set` materializa
`~/.config/rofi/theme.rasi` fuera del repositorio y `config.rasi` lo referencia
mediante `@theme "theme"`. La antigua fuente versionada
`.config/rofi/theme.rasi` fue retirada del árbol de trabajo; la eliminación y
los perfiles declarativos forman parte de la consolidación Git.

### Cursores

Selector implementado y probado visualmente:

```text
~/.local/bin/cursor-selector -> ~/linuxpc-dotfiles/.local/bin/cursor-selector
```

Uso:

```bash
cursor-selector
```

El selector presenta las opciones con Rofi, valida el tema XCursor y el
`manifest.hl` de Hyprcursor elegidos, aplica el cambio inmediato mediante
`hyprctl setcursor` y persiste las variables XCursor e Hyprcursor en
`~/.config/hypr/hyprland.lua`. También actualiza los ajustes GTK 3, GTK 4 y
GSettings activos; si `notify-send` está disponible, muestra una notificación.

| Opción | Tamaño |
|---|---|
| Volantes | 24 |
| Volantes Light | 24 |
| Bibata Modern Ice | 24 |
| Oreo Pink | 32 |
| Oreo Red | 32 |
| Oreo Spark Blue | 32 |
| Oreo Teal | 32 |

Estado comprobado: Bibata Modern Ice, tamaño 24, activo en la sesión de
Hyprland y en GSettings. Los `settings.ini` activos de GTK no están enlazados
al repositorio y los versionados pueden conservar otro estado visual; esta
divergencia permanece diferida según los
[límites de configuración](16-limites-configuracion.md).

Las dependencias y los límites de reconstrucción de los temas se registran en
el [inventario declarativo de Arch Linux](17-inventario-arch.md).

### Modo claro/oscuro

El núcleo de `theme-set` y `theme-toggle` está implementado. El estado actual
se guarda fuera del repositorio en
`${XDG_STATE_HOME:-$HOME/.local/state}/linuxpc/theme-mode`, con `light` o
`dark` como valores válidos. `theme-set` materializa GTK 3 y GTK 4 desde sus
fuentes comunes y fragmentos de modo, y establece en GSettings
`color-scheme` y `gtk-theme`. Papirus-Dark y Bibata Modern Ice tamaño 24
permanecen comunes en los ajustes GTK. La familia y el tamaño se obtienen
de las preferencias de Tipografía.

La integración actual cubre GTK 3, GTK 4, las dos claves GSettings indicadas,
Kitty, Starship, Rofi, Mako y los cuatro colores del groupbar de Hyprland.
`theme-set` valida ambos perfiles de Starship y el tema seleccionado de Rofi,
Mako y Hyprland antes de materializar los archivos runtime. Después aplica
GSettings, intenta aplicar
el groupbar mediante una única evaluación `hyprctl eval`/`hl.config` cuando hay
una instancia accesible, recarga Mako si está activo y escribe
`theme-mode` al final del flujo.

Se comprobaron cambios de modo en GTK (Nemo y Thunar), Kitty, Starship, Rofi,
Mako y Hyprland. La groupbar de Hyprland se validó visualmente en ambos modos.
Las tablas versionadas de Hyprland contienen
exactamente estos valores:

| Modo | Texto activo | Texto inactivo | Fondo activo | Fondo inactivo |
|---|---|---|---|---|
| light | `rgba(4C4F69FF)` | `rgba(9CA0B0FF)` | `rgba(EFF1F5FF)` | `rgba(DCE0E8FF)` |
| dark | `rgba(E3E3E3FF)` | `rgba(B8B8B8FF)` | `rgba(424242FF)` | `rgba(303030FF)` |

Waybar queda fuera deliberadamente del selector global y conserva su estilo
negro en ambos modos. Firefox puede adaptarse al tema del sistema, pero no hay
evidencia de que `theme-set` lo configure directamente. VS Code tampoco forma
parte del selector. `xsettingsd` no participa.

`theme-selector` está enlazado actualmente en `~/.local/bin`; `theme-set` y
`theme-toggle` aún no tienen enlace instalado y pueden invocarse directamente
desde el repositorio. El procedimiento de despliegue está en
[Dotfiles y Git](07-dotfiles-git.md).

### Wallpapers

Motor de fondos:

```text
Hyprpaper
```

Selección activa personal/generada:

```text
~/.config/hypr/hyprpaper.conf
```

Selector gráfico principal:

```text
Matuwall
```

Configuración:

```text
~/.config/matuwall/config.json
```

La configuración activa se enlaza al repositorio mediante el directorio:

```text
~/.config/matuwall -> ~/linuxpc-dotfiles/.config/matuwall
```

`config.json` permanece como un archivo regular dentro del repositorio. No debe
reemplazarse por otro enlace al mismo destino, porque se produciría un bucle de
enlaces y Matuwall no podría cargar la configuración.

Directorio de wallpapers:

```text
~/Imágenes/Wallpapers
```

Matuwall, `wallpaper-selector` y la selección materializada en
`hyprpaper.conf` usan esta misma colección. La ruta fue validada con Matuwall,
que detectó 13 wallpapers disponibles.

La selección actualmente materializada en `hyprpaper.conf` usa `black.jpg` en
`HDMI-A-1` y `DP-2`, y `montanas-neon.jpg` en `DP-1`. Después de aplicar un
wallpaper manualmente mediante Matuwall, su configuración y el estado runtime
coincidieron en los monitores esperados, sin errores observados.

Matuwall se ejecuta mediante `matuwall.service`, habilitado para
`hyprland-session.target`; no se inicia directamente desde el autostart de
Hyprland.

Estado del daemon y del canal IPC:

```bash
matuwall --status
pgrep -af 'matuwall --daemon'
```

Flujo comprobado:

```text
Matuwall
→ linuxpc-wallpaper
→ selección de monitor mediante Rofi
→ actualización de hyprpaper.conf
→ aplicación inmediata mediante hyprctl hyprpaper
```

Backend personalizado:

```text
~/.local/bin/linuxpc-wallpaper
```

El script permite aplicar el wallpaper al monitor central, izquierdo, derecho o a todos los monitores.

`linuxpc-wallpaper` y `wallpaper-selector` consultan `hyprctl monitors -j` y
requieren exactamente tres monitores válidos. Ordenan sus posiciones `x`: el
menor corresponde a Izquierdo, el intermedio a Central y el mayor a Derecho.
La validación efectiva resolvió `DP-1`, `DP-2` y `HDMI-A-1`, respectivamente.
`hyprpaper.conf` materializa la selección activa de imágenes y no es fuente
canónica de la topología física.

Selector anterior conservado como alternativa:

```text
~/.local/bin/wallpaper-selector
```

También se comprobó manualmente: abre Rofi, muestra la colección, permite
seleccionar el monitor y aplica el fondo al monitor esperado sin errores.

Matuwall utiliza temporalmente un parche local en:

```text
/usr/lib/python3.14/site-packages/matuwall/ui/content.py
```

Respaldo del archivo original:

```text
~/.local/share/linuxpc-backups/matuwall/content.py.original
```

Configuración requerida en Matuwall:

```json
"wall_mode_only": true
```

Script de mantenimiento del parche:

```text
~/.local/bin/matuwall-linuxpc-patch
```

Comandos disponibles:

```bash
matuwall-linuxpc-patch status
matuwall-linuxpc-patch apply
matuwall-linuxpc-patch restore
```

> Una actualización de Matuwall puede sobrescribir el parche. Después de actualizar, ejecuta `matuwall-linuxpc-patch status` y, si corresponde, `matuwall-linuxpc-patch apply`.

### Hyprsunset
```text
~/.config/hypr/hyprsunset.conf
~/.local/bin/hyprsunset-selector
```

Hyprsunset arranca con la sesión de Hyprland. LinuxPC Settings abre
`hyprsunset-selector`, que permite desactivar la corrección de color o elegir
temperaturas de 3000 K, 3500 K, 4000 K, 4500 K y 5000 K mediante Rofi. El
selector comprueba que Hyprsunset esté ejecutándose y aplica el cambio mediante
`hyprctl hyprsunset`. El selector, sus temperaturas y la reversión mediante
`Apagado` se comprobaron visualmente.

### Starship

```text
~/.config/starship/active.toml
```

Las fuentes declarativas son los perfiles versionados
`.config/starship/themes/{light,dark}.toml`. `.zshrc` configura
`STARSHIP_CONFIG` para que Starship lea
efectivamente `~/.config/starship/active.toml`, que `theme-set` materializa
fuera de Git. La configuración antigua `.config/starship.toml` y su enlace
`~/.config/starship.toml` fueron retirados. Después de `theme-set`, el perfil
seleccionado se refleja en el siguiente prompt; este flujo no requiere
`exec zsh`.

El módulo `hostname` usa `format = "[@$hostname]($style) "`; conserva el
estilo personal y obtiene el hostname del sistema en tiempo de ejecución. Con
el hostname actual `arch`, el renderizado validado es `@arch`, sin codificarlo
en la configuración.

### Btop

```text
~/.config/btop/btop.conf
```

Temas personalizados:

```text
~/.config/btop/themes/blanco.theme
~/.config/btop/themes/oskr.theme
```

### Fastfetch

```text
~/.config/fastfetch/config.jsonc
~/.config/fastfetch/ascii/logo.txt
```

## Shell

Shell principal:

```text
Zsh
```

Configuración:

```text
~/.zshrc
```

Funciones y alias relevantes:

```text
ls -> eza
ll -> eza -lah
cat -> bat
actualizar -> yay -Syu
```

`actualizar` es un alias definido, no una sustitución de la revisión manual de
actualizaciones ni de sus riesgos.

Funciones personalizadas:

```text
btop-blanco
btop-oskr
go dc
go ff
copysalida
```

### copysalida

`copysalida` copia automáticamente la salida del último comando desde Kitty al
portapapeles mediante `kitten @ get-text --extent=last_cmd_output | wl-copy`.
Depende de Zsh, de la shell integration efectiva de Kitty y de `wl-copy`.

La activación global se controla mediante el archivo local persistente y no
versionado `~/.cache/copysalida-enabled`: si existe, la función queda activa;
si no existe, no copia. En el estado comprobado, el archivo existe. Su
existencia persiste entre shells y sesiones, y `copysalida off` lo elimina.
El estado de ejecución de `_ksi_preexec`, `_ksi_precmd` y `_copy_last_output`
pertenece a la instancia activa de Zsh; la implementación exige que los dos
primeros hooks existan y estén registrados en sus arrays efectivos. El
contenido e historial del portapapeles son estados de ejecución separados y
pueden limpiarse entre sesiones. Cuando la integración falta, se abstiene de
consultar Kitty y no modifica el portapapeles.

Kitty debe ejecutar `_ksi_precmd` antes de `_copy_last_output`, porque ese hook
emite los marcadores que delimitan `last_cmd_output`. `_ensure_copy_last_output_order()`
detecta la integración durante el primer ciclo de prompt de una Kitty nueva,
mueve `_copy_last_output` después de `_ksi_precmd` mediante `add-zsh-hook` y se
elimina a sí mismo. Conserva los hooks de Starship y
`_kitty_set_dynamic_title`, y no se registra fuera de Kitty.

La integración automática de Kitty no se vuelve a cargar después de `exec zsh`.
En ese caso desaparecen los hooks `_ksi_*` y `copysalida` queda protegida por la
guarda anterior. La verificación manual realizada el 10 de octubre de 2026
confirmó el orden esperado, copió exactamente `COPYSALIDA_FINAL_TEST` y no
modificó el portapapeles después de `exec zsh` con
`COPYSALIDA_GUARD_TEST`.

Para verificarlo en una Kitty nueva:

Ejecuta cada comando individualmente y espera a que reaparezca el prompt antes
de ejecutar el siguiente.

```zsh
print -l -- $precmd_functions
copysalida on
printf 'COPYSALIDA_FINAL_TEST\n'
```

El orden debe mostrar `_ksi_precmd` antes de `_copy_last_output` y el
portapapeles debe contener únicamente la línea de prueba. Después de `exec zsh`,
una nueva salida debe dejar el portapapeles sin cambios.

La función `ytm` fue retirada junto con las aplicaciones dedicadas de YouTube
Music. La vía mantenida se define en [Navegadores](#navegadores).

## Scripts personales

Ruta:

```text
~/.local/bin
```

Script de apagado:

```text
~/.local/bin/Apagar
```

Contenido:

```bash
#!/bin/bash
systemctl poweroff
```

## HDD compartido

Punto de montaje:

```text
/mnt/hdd
```

Verificación:

```bash
findmnt /mnt/hdd
```

## Repositorio de dotfiles

Ruta local:

```text
~/linuxpc-dotfiles
```

Repositorio remoto:

```text
github.com/1oskr/linuxpc-dotfiles
```

Las configuraciones activas de Hyprland están enlazadas al repositorio mediante enlaces simbólicos.

Ejemplo:

```text
~/.config/hypr -> ~/linuxpc-dotfiles/.config/hypr
```

## Comandos de diagnóstico

### Sistema

```bash
uname -a
```

```bash
lsblk -o NAME,SIZE,FSTYPE,LABEL,UUID,MOUNTPOINTS,MODEL
```

```bash
findmnt
```

### Hyprland

```bash
hyprctl monitors
```

```bash
hyprctl clients
```

```bash
hyprctl reload
```

### Procesos

```bash
pgrep -af waybar
```

```bash
pgrep -af hyprsunset
```

```bash
pgrep -af hyprpaper
```

## Precauciones

- No editar archivos del sistema sin revisar antes su contenido.
- Editar configuraciones con Visual Studio Code.
- Probar cambios antes de subirlos a Git.
- Verificar `git status` antes de hacer commit.
- No guardar claves SSH, tokens ni contraseñas en el repositorio.
- Mantener copias de seguridad antes de cambios importantes.

## Acceso remoto

### SSH

SSH es el único canal remoto mantenido para administrar Arch desde macOS.

Estado verificado:

- `sshd.service` habilitado y activo;
- IP fija de Arch: `192.168.1.50`;
- autenticación exclusivamente mediante clave pública;
- autenticación por contraseña desactivada;
- acceso desde macOS mediante `ssh arch`.

Configuración del Mac:

```sshconfig
Host arch
    HostName 192.168.1.50
    User oscar
    IdentityFile ~/.ssh/id_ed25519
    PreferredAuthentications publickey
    PasswordAuthentication no
```
Uso:

```bash
ssh arch
```

Configuración local de seguridad en Arch:

```text
/etc/ssh/sshd_config.d/99-local.conf
```

Contenido:

```text
PasswordAuthentication no
KbdInteractiveAuthentication no
```

### Visual Studio Code Remote SSH

Se utiliza para editar archivos de Arch desde Visual Studio Code en macOS mediante el host:

```text
arch
```

### Servicios eliminados

Se desinstalaron de Arch:

```text
rustdesk-bin
sunshine-bin
sunshine-bin-debug
```

Moonlight no estaba instalado en Arch.

SSH queda como único canal remoto mantenido.

No existe display manager. El inicio gráfico actual conserva el flujo de
inicio de sesión en TTY seguido de `start-hyprland`; esta decisión no bloquea
P1-12 ni forma parte de su alcance obligatorio. El acceso remoto relevante
para ese proyecto sigue siendo SSH, no un escritorio gráfico remoto.
