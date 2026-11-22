# Atajos de Thunar

Thunar está instalado en la versión `4.20.10-1` de Arch Linux. Este documento
describe los aceleradores presentes en `~/.config/Thunar/accels.scm`, la acción
personalizada de `uca.xml` y el estado persistido de Xfconf.

Los aceleradores fueron inspeccionados desde archivos persistidos. No se
inició Thunar ni se realizaron pruebas interactivas. Por ello, las entradas se
marcan como **configuradas; pendientes de prueba**. `xfconf-query` tampoco pudo
acceder al bus de sesión desde este entorno; el XML persistido sí fue leído.

Thunar no tiene un atajo global en Hyprland. `SUPER + E` pertenece a Hyprland y
abre Yazi mediante `kitty -e yazi`.

## Leyenda

| Notación | Significado |
|---|---|
| `CTRL` / `ALT` / `SHIFT` | Modificadores de teclado. |
| `Primary` | `CTRL` en la configuración GTK. |
| `KP_Add`, `KP_Subtract`, `KP_0` | Teclas equivalentes del teclado numérico. |
| `Reload` / `Search` | Teclas multimedia o nombres que GTK recibe del teclado. |

## Atajos esenciales

| Atajo | Función | Origen | Estado | Observaciones |
|---|---|---|---|---|
| `CTRL + C` / `CTRL + X` / `CTRL + V` | Copiar / cortar / pegar | Predeterminado | Configurado; pendiente | Portapapeles GTK. |
| `ALT + Backspace` | Mover a la papelera | Indeterminado; persistido | Configurado; pendiente | No se atribuye a personalización sin evidencia. |
| `CTRL + ALT + Backspace` | Eliminar permanentemente | Indeterminado; persistido | Configurado; pendiente | Acción destructiva. |
| `F2` | Renombrar | Predeterminado | Configurado; pendiente | |
| `CTRL + SHIFT + N` | Crear carpeta | Predeterminado | Configurado; pendiente | |
| `CTRL + F` | Buscar archivos | Predeterminado | Configurado; pendiente | `Escape` cancela la búsqueda. |
| `CTRL + S` | Seleccionar por patrón | Predeterminado | Configurado; pendiente | No es la búsqueda de archivos. |
| `F3` | Alternar vista dividida | Predeterminado | Configurado; pendiente | La posición queda persistida en Xfconf. |
| `CTRL + H` | Mostrar archivos ocultos | Predeterminado | Configurado; pendiente | El estado persistido indica ocultos visibles. |

## Navegación y ubicaciones

| Atajo | Función | Origen | Estado | Observaciones |
|---|---|---|---|---|
| `ALT + ↑` | Abrir directorio padre | Predeterminado | Configurado; pendiente | |
| `ALT + ←` / `ALT + →` | Retroceder / avanzar en historial | Predeterminado | Configurado; pendiente | |
| `ALT + Home` | Abrir Home | Predeterminado | Configurado; pendiente | |
| `CTRL + L` / `ALT + D` | Introducir ubicación | Predeterminado | Configurado; pendiente | Dos acciones de ubicación. |
| `F5` / `Reload` / `CTRL + R` | Recargar vista | Predeterminado | Configurado; pendiente | Son aceleradores alternativos. |
| `CTRL + D` | Abrir ubicaciones de envío | Predeterminado | Configurado; pendiente | No confundir con eliminar. |

Los marcadores de GTK se encuentran en `~/.config/gtk-3.0/bookmarks` y apuntan
a `Descargas`, el HDD compartido y varias rutas de Google Drive. Los marcadores
no tienen aceleradores específicos declarados en `accels.scm`.

## Pestañas y ventanas

| Atajo | Función | Origen | Estado | Observaciones |
|---|---|---|---|---|
| `CTRL + T` | Crear pestaña | Predeterminado | Configurado; pendiente | |
| `CTRL + W` | Cerrar pestaña | Predeterminado | Configurado; pendiente | |
| `CTRL + PageUp` / `CTRL + SHIFT + Tab` | Pestaña anterior | Predeterminado | Configurado; pendiente | Incluye `ISO_Left_Tab`. |
| `CTRL + PageDown` / `CTRL + Tab` | Pestaña siguiente | Predeterminado | Configurado; pendiente | |
| `CTRL + N` | Nueva ventana | Predeterminado | Configurado; pendiente | |
| `CTRL + Q` | Cerrar ventana | Predeterminado | Configurado; pendiente | |
| `CTRL + SHIFT + W` | Cerrar todas las ventanas | Predeterminado | Configurado; pendiente | Riesgo de cerrar varias instancias. |
| `F3` | Alternar vista dividida | Predeterminado | Configurado; pendiente | No hay atajo persistido para cambiar el panel enfocado. |

## Selección y portapapeles

| Atajo | Función | Origen | Estado | Observaciones |
|---|---|---|---|---|
| `CTRL + A` | Seleccionar todos los archivos | Predeterminado | Configurado; pendiente | |
| `CTRL + SHIFT + I` | Invertir selección | Predeterminado | Configurado; pendiente | |
| `Escape` | Deseleccionar o cancelar búsqueda | Predeterminado | Configurado; pendiente | Depende del contexto. |
| `CTRL + C` / `CTRL + Insert` | Copiar selección | Predeterminado | Configurado; pendiente | |
| `CTRL + X` | Cortar selección | Predeterminado | Configurado; pendiente | |
| `CTRL + V` | Pegar | Predeterminado | Configurado; pendiente | |
| `CTRL + Z` / `CTRL + SHIFT + Z` | Deshacer / rehacer | Predeterminado | Configurado; pendiente | |

## Creación, renombrado y eliminación

| Atajo | Función | Origen | Estado | Observaciones |
|---|---|---|---|---|
| `CTRL + SHIFT + N` | Crear carpeta | Predeterminado | Configurado; pendiente | |
| `F2` | Renombrar selección | Predeterminado | Configurado; pendiente | |
| `ALT + Backspace` | Mover a papelera | Indeterminado; persistido | Configurado; pendiente | No se demostró que sea una personalización. |
| `CTRL + ALT + Backspace` | Eliminar permanentemente | Indeterminado; persistido | Configurado; pendiente | Confirmar cuidadosamente antes de usar. |

## Búsqueda y filtros

| Atajo | Función | Origen | Estado | Observaciones |
|---|---|---|---|---|
| `CTRL + F` / `Search` | Buscar archivos | Predeterminado | Configurado; pendiente | `Search` es el acelerador alternativo. |
| `Escape` | Cancelar búsqueda | Predeterminado | Configurado; pendiente | También cancela selección. |
| `CTRL + S` | Seleccionar por patrón | Predeterminado | Configurado; pendiente | Abre la selección masiva por patrón. |

## Visualización y ordenamiento

| Atajo | Función | Origen | Estado | Observaciones |
|---|---|---|---|---|
| `CTRL + 1` / `CTRL + 2` / `CTRL + 3` | Iconos / lista detallada / lista compacta | Predeterminado | Configurado; pendiente | Xfconf conserva lista detallada como última vista. |
| `F3` | Vista dividida | Predeterminado | Configurado; pendiente | Separador persistido en Xfconf. |
| `F9` | Alternar panel lateral | Predeterminado | Configurado; pendiente | |
| `CTRL + B` | Panel lateral de accesos | Predeterminado | Configurado; pendiente | |
| `CTRL + E` | Panel lateral en modo árbol | Predeterminado | Configurado; pendiente | |
| `CTRL + M` | Mostrar u ocultar barra de menú | Predeterminado | Configurado; pendiente | Xfconf conserva la barra oculta. |
| `CTRL + H` | Mostrar archivos ocultos | Predeterminado | Configurado; pendiente | Xfconf conserva `last-show-hidden=true`. |
| `CTRL + +` / `CTRL + -` / `CTRL + 0` | Aumentar / reducir / restablecer zoom | Predeterminado | Configurado; pendiente | También existen equivalentes numéricos. |

La configuración persistida registra orden por nombre ascendente, lista
detallada y barra de estado visible. No se observó un acelerador asignado a
ordenar por tipo, tamaño, fecha o sentido inverso; esas opciones quedan en los
menús de vista.

## Marcadores y directorios

Los seis marcadores de `~/.config/gtk-3.0/bookmarks` son ubicaciones GTK, no
combinaciones de teclado. No hay aceleradores específicos para seleccionarlos.
Se accede a ellos desde el panel lateral y el menú de marcadores.

## Propiedades y permisos

| Atajo | Función | Origen | Estado | Observaciones |
|---|---|---|---|---|
| `ALT + Enter` | Abrir propiedades | Predeterminado | Configurado; pendiente | Permite revisar permisos y metadatos. |
| `CTRL + ALT + Backspace` | Eliminación permanente | Indeterminado; persistido | Configurado; pendiente | No es una acción de permisos. |

No existe un acelerador directo para abrir el diálogo de permisos ni para
modificar permisos por lote; esas operaciones se realizan desde Propiedades.

## Acciones personalizadas y extensiones

### Open Terminal Here

`~/.config/Thunar/uca.xml` contiene una acción personalizada:

| Acción | Comando | Atajo | Origen | Estado | Observaciones |
|---|---|---|---|---|---|
| Open Terminal Here | `exo-open --working-directory %f --launch TerminalEmulator` | Ninguno | Personalizado | Configurado; pendiente | `exo-open` está instalado; no hay acelerador asignado. |

Extensiones proporcionadas por el paquete `thunar`:

- `thunar-apr.so`;
- `thunar-sbr.so`;
- `thunar-uca.so`;
- `thunar-wallpaper-plugin.so`.

No están instalados `thunar-archive-plugin`, `thunar-volman`,
`thunar-media-tags-plugin`, `tumbler` ni `xfce4-settings`. `file-roller` sí está
instalado, pero eso no demuestra integración de archivado dentro de Thunar.

## Funciones sin atajo directo

El mapa persistido deja sin acelerador directo acciones como:

- abrir Home, red, sistema de archivos o papelera desde sus acciones internas;
- vaciar papelera;
- duplicar archivos o crear enlaces;
- abrir preferencias;
- configurar columnas;
- cambiar aplicación predeterminada;
- activar previsualización de imágenes;
- cambiar el sentido y el criterio de ordenamiento;
- cambiar el panel enfocado en vista dividida;
- ejecutar `Open Terminal Here`.

La ausencia de acelerador no indica un error; estas funciones siguen
disponibles desde menús o paneles.

## Conflictos y particularidades

- `SUPER + E` es un atajo de Hyprland que abre Yazi, no Thunar.
- No hay colisiones exactas entre los aceleradores de Thunar y los atajos
  globales inspeccionados de Hyprland.
- Kitty no intercepta los atajos de Thunar porque Thunar es una aplicación GTK
  independiente.
- `Escape` se reutiliza para cancelar búsqueda y deseleccionar según el estado
  de la interfaz.
- `ALT + Backspace` y `CTRL + ALT + Backspace` tienen funciones diferentes;
  la segunda es especialmente destructiva.
- La lectura de archivos persistidos no prueba que cada acelerador funcione en
  la sesión actual.

## Referencias y estado de verificación

| Fuente | Uso | Estado |
|---|---|---|
| `~/.config/Thunar/accels.scm` | Aceleradores GTK de Thunar | Inspeccionado; no probado interactivamente |
| `~/.config/Thunar/uca.xml` | Acción personalizada | Inspeccionado; no probado interactivamente |
| `~/.config/xfce4/xfconf/xfce-perchannel-xml/thunar.xml` | Estado visual persistido | Inspeccionado; consulta Xfconf pendiente |
| `~/.config/gtk-3.0/settings.ini` | Tema y preferencias GTK | Inspeccionado |
| `~/.config/gtk-3.0/bookmarks` | Ubicaciones GTK | Inspeccionado |
| [`Hyprland`](hyprland.md) | Atajo global que abre Yazi | Documentado en el repositorio |
| [`Yazi`](yazi.md) | Alternativa de explorador de teclado | Documentado en el repositorio |

## Recomendaciones futuras

1. Probar los aceleradores en una sesión controlada antes de marcarlos como
   comprobados.
2. Considerar un atajo para `Open Terminal Here` si la acción forma parte del
   flujo habitual.
3. Evaluar extensiones de archivado, volúmenes y miniaturas solo si son
   necesarias para el uso de Thunar.
4. Versionar posteriormente la configuración personal reproducible, sin
   convertir el estado efímero de Xfconf en una nueva fuente de verdad.
