# Recuperación del sistema

## Objetivo

Registrar los procedimientos mínimos para diagnosticar y recuperar:

- GRUB;
- Arch Linux;
- Bazzite;
- el HDD compartido;
- los dotfiles.

## Recuperación de GRUB desde Arch ISO

Este procedimiento repara el gestor de arranque desde un medio externo. No
realiza un rollback de la raíz de Arch ni repara la EFI propia de Bazzite.

### Alcance y evidencia de la prueba P1-06

El 2026-08-08 se probó desde un USB Ventoy con
`archlinux-2026.07.01-x86_64.iso`, iniciado correctamente en modo UEFI. La
reparación actuó sobre la raíz Btrfs de Arch, `/dev/nvme0n1p8` (subvolumen
`@`), y la EFI principal, `/dev/nvme0n1p1` (UUID `C8AA-8DB4`).

Antes de realizar escrituras se verificó en solo lectura que ambas podían
montarse. También se comprobó que `arch-chroot /mnt` y `efibootmgr` funcionaban
dentro del chroot; que la EFI principal contenía
`/EFI/GRUB/grubx64.efi` y `/EFI/Microsoft/Boot/bootmgfw.efi`; y que la EFI
separada de Bazzite, `/dev/nvme0n1p5` (UUID `09A5-B5D0`), contenía
`/EFI/fedora/grubx64.efi`.

Antes de reparar se creó el respaldo local
`/root/p1-06-grub-backup-20260808M`, que contiene `GRUB/grubx64.efi`,
`grub.cfg`, `/etc/default/grub`, `/etc/grub.d/40_custom` y
`efibootmgr-before.txt`.

### 1. Identificar particiones

```bash
lsblk -o NAME,SIZE,FSTYPE,LABEL,UUID,MOUNTPOINTS
```

Particiones relevantes:

```text
/dev/nvme0n1p1 -> EFI principal
/dev/nvme0n1p8 -> raíz Btrfs de Arch, subvolumen @
```

### 2. Montar Arch

```bash
mount -o subvol=@ /dev/nvme0n1p8 /mnt
mount --mkdir /dev/nvme0n1p1 /mnt/boot/efi
mount -o subvol=@home /dev/nvme0n1p8 /mnt/home
```

### 3. Entrar al sistema

```bash
arch-chroot /mnt
```

### 4. Reinstalar GRUB

```bash
grub-install \
  --target=x86_64-efi \
  --efi-directory=/boot/efi \
  --bootloader-id=GRUB \
  --recheck
```

### 5. Regenerar configuración

```bash
grub-mkconfig -o /boot/grub/grub.cfg
```

El resultado de `grub-install` fue `Installation finished. No error reported.`
El `grub.cfg` regenerado contenía Arch Linux, Windows Boot Manager en
`/dev/nvme0n1p1`, Windows Boot Manager antiguo en `/dev/sda1`, Bazzite y Arch
Linux snapshots.

### 6. Verificar el resultado

La EFI de Bazzite no se modificó. Se conservaron las entradas UEFI relevantes
para GRUB, Windows principal, Fedora/Bazzite y Windows antiguo del HDD; el
orden de arranque no cambió de forma relevante.

Tras retirar el USB y reiniciar desde el SSD, se verificó el arranque correcto
de Arch Linux, Bazzite y Windows.

### Limitaciones de la prueba

- No se probó la reparación de la EFI de Bazzite.
- No se probó restaurar los archivos del respaldo local.
- No se simuló una pérdida o corrupción de la EFI principal ni de las entradas
  UEFI.

### 7. Salir y desmontar

```bash
exit
umount -R /mnt
reboot
```

## Recuperación de la raíz de Arch

Los mecanismos de recuperación de la raíz tienen alcances diferentes:

- el arranque temporal de un snapshot mediante OverlayFS permite comprobar un
  estado anterior sin convertirlo en la raíz permanente y está documentado en
  [Snapshots con Snapper](10-snapshots-snapper.md);
- el rollback permanente sustituye de forma controlada el subvolumen `@` y
  está documentado en
  [Rollback permanente de Arch Linux](14-rollback-permanente.md);
- la recuperación desde Arch ISO se utiliza cuando el sistema normal o GRUB no
  permiten acceder de forma segura a la instalación.

El subvolumen `@home` es independiente. Un rollback de `@` no restaura ni
revierte `/home`.

## Diagnóstico de arranque

### Entradas UEFI

```bash
sudo efibootmgr -v
```

### Configuración de GRUB

```bash
grep -E 'GRUB_TIMEOUT|GRUB_DISABLE_OS_PROBER' /etc/default/grub
```

### Entrada de Bazzite

```bash
cat /etc/grub.d/40_custom
```

## Recuperación del HDD compartido

### Verificar detección

```bash
lsblk -o NAME,SIZE,FSTYPE,LABEL,UUID,MOUNTPOINTS,MODEL
```

### Verificar montaje

Arch:

```bash
findmnt /mnt/hdd
```

Bazzite:

```bash
findmnt /var/mnt/hdd
```

### Verificar integridad sin modificar

```bash
sudo ntfsfix --no-action /dev/sda3
```

### Revisar mensajes del kernel

```bash
sudo dmesg | grep -Ei 'ntfs|sda3|write|read-only|ro'
```

### Desmontar de forma segura

Arch:

```bash
sudo umount /mnt/hdd
```

Bazzite:

```bash
sudo umount /var/mnt/hdd
```

## Recuperación de dotfiles

### Clonar repositorio

```bash
git clone git@github.com:1oskr/linuxpc-dotfiles.git ~/linuxpc-dotfiles
```

### Revisar contenido

```bash
cd ~/linuxpc-dotfiles
git status
git log --oneline --decorate -10
```

### Restaurar archivos manualmente

Ejemplo:

```bash
cp ~/linuxpc-dotfiles/.zshrc ~/.zshrc
cp ~/linuxpc-dotfiles/.local/bin/Apagar ~/.local/bin/Apagar
chmod +x ~/.local/bin/Apagar
```

### Restaurar configuraciones con enlaces simbólicos

Ejemplo para Hyprland:

```bash
mv ~/.config/hypr ~/.config/hypr.backup
ln -s ~/linuxpc-dotfiles/.config/hypr ~/.config/hypr
```

### Restaurar scripts individuales

Para recuperar **LinuxPC Settings**, comprueba que el checkout contenga
el ejecutable y los dos módulos descritos en [Tipografía](07-dotfiles-git.md#tipografía)
antes de restaurar el enlace `~/.local/bin/linuxpc-settings`. Los perfiles
de los navegadores y el estado personal del panel se recuperan por separado.
Los paquetes requeridos figuran en el manifiesto oficial de Arch. Tras abrir
el panel, confirma el tamaño guardado y su lectura en GTK 3 y GTK 4. Para
reproducir la apariencia exacta restaura también las fuentes personales del
[inventario de Arch](17-inventario-arch.md#dependencias-externas).

El script de grabación se despliega mediante un enlace individual, preservando
una copia independiente del contenido local, incluso si el archivo activo ya es
un enlace simbólico:

```bash
repo="$HOME/linuxpc-dotfiles/.local/bin"
for file in screen-record-toggle; do
    backup="$HOME/.local/bin/$file-backup-$(date +%Y%m%d-%H%M%S)"
    test ! -e "$backup"
    test ! -L "$backup"
    test -f "$HOME/.local/bin/$file"
    cp --dereference --preserve=mode,timestamps "$HOME/.local/bin/$file" "$backup"
    cmp -s "$HOME/.local/bin/$file" "$backup"
    rm "$HOME/.local/bin/$file"
    ln -s "$repo/$file" "$HOME/.local/bin/$file"
done
```

Para revertir el script, se retira únicamente su enlace y se restaura el
respaldo correspondiente con `cp -a`. Los respaldos locales no deben
considerarse disponibles durante una recuperación en otra instalación.

**Registro histórico:** la migración de WordReference conservó el respaldo
`~/.local/bin/wordreference-toggle-backup-20261030-154832` en esta máquina.
El script y su enlace activo fueron retirados; no forman parte del despliegue
actual. La webapp de Firefox permanece disponible por su lanzador propio.

### Incorporar Yazi mediante enlaces individuales

Yazi conserva cinco archivos declarativos en el repositorio y sus plugins en
`~/.config/yazi/plugins/`. Antes de enlazar los archivos debe respaldarse cada
archivo activo; no debe enlazarse el directorio completo porque eso mezclaría
plugins generados con la configuración versionada.

El procedimiento siguiente crea un respaldo nuevo y no sobrescribe uno
existente:

```bash
set -eu

repo="$HOME/linuxpc-dotfiles/.config/yazi"
active="$HOME/.config/yazi"
backup="$HOME/.config/yazi-backup-$(date +%Y%m%d-%H%M%S)"
files="init.lua keymap.toml package.toml theme.toml yazi.toml"

test ! -e "$backup"
test -d "$active/plugins"
test ! -L "$active/plugins"
mkdir -m 700 "$backup"

for file in $files; do
    test -f "$active/$file"
    test ! -L "$active/$file"
    test -f "$repo/$file"
    cmp -s "$active/$file" "$repo/$file"
    cp -a "$active/$file" "$backup/$file"
    cmp -s "$backup/$file" "$active/$file"
done

for file in $files; do
    rm "$active/$file"
    ln -s "$repo/$file" "$active/$file"
done
```

La instalación o regeneración posterior de plugins debe utilizar `package.toml`
sin copiar `plugins/` al repositorio. No se ejecuta `ya pkg` como parte de este
procedimiento. Las operaciones de `ya pkg` que modifiquen el manifiesto deben
tratarse como cambios deliberados del repositorio.

Para revertir la migración, se retiran únicamente los cinco enlaces y se
restauran los archivos del respaldo utilizado:

```bash
backup="$HOME/.config/yazi-backup-YYYYMMDD-HHMMSS"
files="init.lua keymap.toml package.toml theme.toml yazi.toml"

for file in $files; do
    test -L "$HOME/.config/yazi/$file"
    unlink "$HOME/.config/yazi/$file"
    cp -a "$backup/$file" "$HOME/.config/yazi/$file"
done
```

El respaldo de una máquina concreta no debe considerarse disponible durante
una instalación nueva; debe crearse uno nuevo antes de sustituir archivos.

## Recuperación de navegadores

- Para recuperar la selección de navegadores, usa el
  [inventario de Arch](17-inventario-arch.md#categorías-funcionales-y-tabla-principal).
  El manifiesto oficial incluye Firefox y Chromium. Comprueba la aplicación
  predeterminada con `gio mime x-scheme-handler/https` y reproduce una
  muestra en Chromium para verificar los atajos multimedia.

## Recuperación ante errores en `/etc/fstab`

### Verificar sintaxis

```bash
sudo findmnt --verify
```

### Recargar systemd

```bash
sudo systemctl daemon-reload
```

### Probar montajes

```bash
sudo mount -a
```

### Si el sistema entra en modo de emergencia

Editar `/etc/fstab`, comentar la línea problemática y volver a ejecutar:

```bash
sudo systemctl daemon-reload
sudo mount -a
```

## Precauciones

- No ejecutar `mkfs`, `wipefs`, `fdisk` ni `parted` sin identificar el disco exacto.
- No usar `git reset --hard` sin respaldo.
- No modificar entradas EFI sin revisar antes `efibootmgr -v`.
- No usar `ntfsfix` como sustituto de `chkdsk`.
- No reparar Btrfs sin diagnóstico previo.
- No desmontar particiones con archivos abiertos.

## Respaldo manual de `/etc`

Respaldo creado:

```text
/mnt/hdd/Backups/etc/etc-2026-07-23-0600.tar.gz
```

Verificaciones realizadas:

- listado interno con `tar -tzf`;
- checksum SHA-256;
- resultado: respaldo íntegro.

Checksum:

```text
a6ec126acc44d5e886f8652d4b13069c7f9399c4a482ef6fed9612d9ec70ad23
```

Advertencia:

- el respaldo puede contener configuraciones sensibles;
- no debe subirse a GitHub;
- los sockets temporales de GnuPG fueron omitidos por `tar`, lo cual es normal.

## Prueba de recuperación de dotfiles

Se realizó una clonación limpia del repositorio en una carpeta temporal:

```text
/tmp/linuxpc-dotfiles-test
```

Comandos usados:

```bash
rm -rf /tmp/linuxpc-dotfiles-test
git clone git@github.com:1oskr/linuxpc-dotfiles.git /tmp/linuxpc-dotfiles-test
git -C /tmp/linuxpc-dotfiles-test status
git -C /tmp/linuxpc-dotfiles-test log -1 --oneline
```

Resultado:

- clonación completada correctamente;
- rama `main` sincronizada con `origin/main`;
- árbol de trabajo limpio;
- último commit verificado: `6cfc2d9`.
