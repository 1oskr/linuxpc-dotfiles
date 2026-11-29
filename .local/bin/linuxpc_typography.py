"""Persist and materialize LinuxPC typography preferences."""

import fcntl
import json
import os
from pathlib import Path
import re
import shutil
import stat
import subprocess
import sys
from tempfile import NamedTemporaryFile

from gi.repository import Gio, GLib

DEFAULTS = {"family": "Google Sans Flex 9pt", "size": 12, "thunar": 16, "kitty": None}
MIN_SIZE, MAX_SIZE = 6, 48
CONFIG = Path(GLib.get_user_config_dir())
STATE = Path(GLib.get_user_state_dir()) / "linuxpc"
PREFERENCES = STATE / "typography.json"
CSS_START = "/* LinuxPC typography: Thunar */"
CSS_END = "/* End LinuxPC typography */"


def validate(values):
    if not isinstance(values, dict) or values.keys() != DEFAULTS.keys():
        raise ValueError("Preferencias de tipografía incompletas")
    family = values["family"]
    if not isinstance(family, str) or not family or any(ord(char) < 32 for char in family):
        raise ValueError("Familia tipográfica no válida")
    for key in ("size", "thunar", "kitty"):
        value = values[key]
        if key != "size" and value is None:
            continue
        if type(value) is not int or not MIN_SIZE <= value <= MAX_SIZE:
            raise ValueError(f"El tamaño debe estar entre {MIN_SIZE} y {MAX_SIZE} pt")
    return values


def load():
    try:
        return validate(json.loads(PREFERENCES.read_text()))
    except FileNotFoundError:
        return DEFAULTS.copy()


def font_name(values):
    return f"{values['family']} {values['size']}"


def gtk_settings(original, font):
    # Update only [Settings], preserving the other keys and comments.
    section = re.search(r"(?m)^\[Settings\][ \t]*(?:\r?\n|$)", original)
    if section is None:
        if original:
            raise ValueError("El archivo GTK no contiene la sección [Settings]")
        return f"[Settings]\ngtk-font-name={font}\n"
    start = section.end()
    next_section = re.search(r"(?m)^\[", original[start:])
    end = start + next_section.start() if next_section else len(original)
    body = original[start:end]
    pattern = r"(?m)^[ \t]*gtk-font-name[ \t]*=[^\r\n]*"
    line = f"gtk-font-name={font}"
    if re.search(pattern, body):
        body = re.sub(pattern, lambda _match: line, body)
    else:
        body = line + "\n" + body
    header = original[:start]
    return header + ("" if header.endswith("\n") else "\n") + body + original[end:]


def thunar_css(original, size):
    managed = re.escape(CSS_START) + r".*?" + re.escape(CSS_END) + r"(?:\r?\n)?"
    original, count = re.subn(managed, "", original, flags=re.S)
    if not count:
        # Migrate the existing standalone rule without touching other selectors or declarations.
        original = re.sub(
            r"(?m)^\.thunar[ \t]*\{\s*font-size:\s*16pt;\s*\}[ \t]*(?:\r?\n|$)",
            "", original, count=1,
        )
    if size is None:
        return original
    separator = "\n" if original and not original.endswith("\n") else ""
    return f"{original}{separator}{CSS_START}\n.thunar {{ font-size: {size}pt; }}\n{CSS_END}\n"


def replace(path, data, mode):
    if data is None:
        path.unlink(missing_ok=True)
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(dir=path.parent, prefix=f".{path.name}.", delete=False) as output:
        temporary = Path(output.name)
    try:
        temporary.write_bytes(data)
        temporary.chmod(mode)
        temporary.replace(path)
    finally:
        temporary.unlink(missing_ok=True)


def apply(values):
    validate(values)
    STATE.mkdir(parents=True, exist_ok=True)
    with (STATE / "appearance.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        return apply_locked(values)


def apply_locked(values):
    settings = Gio.Settings.new("org.gnome.desktop.interface")
    font = font_name(values)
    old_font = settings.get_string("font-name")
    if old_font != font and not settings.is_writable("font-name"):
        raise ValueError("GSettings no permite cambiar la fuente")

    gtk3 = CONFIG / "gtk-3.0"
    gtk4 = CONFIG / "gtk-4.0"
    css_path = gtk3 / "gtk.css"
    kitty_path = CONFIG / "kitty" / "typography.conf"
    changes = {
        gtk3 / "settings.ini": lambda data: gtk_settings(data, font),
        gtk4 / "settings.ini": lambda data: gtk_settings(data, font),
        css_path: lambda data: thunar_css(data, values["thunar"]),
        kitty_path: lambda _data: f"font_size {values['kitty'] or values['size']}\n",
        PREFERENCES: lambda _data: json.dumps(values, ensure_ascii=False, indent=2) + "\n",
    }
    pending = {}
    for path, transform in changes.items():
        if path.is_symlink() or (path.exists() and not path.is_file()):
            raise ValueError(f"El destino debe ser un archivo regular: {path}")
        original = path.read_bytes() if path.exists() else None
        updated = transform((original or b"").decode()).encode()
        if updated != (original or b""):
            mode = stat.S_IMODE(path.stat().st_mode) if original is not None else 0o600
            pending[path] = (original, updated, mode)

    written = []
    try:
        for path, (_original, updated, mode) in pending.items():
            replace(path, updated, mode)
            written.append(path)
        if old_font != font:
            if not settings.set_string("font-name", font):
                raise ValueError("No se pudo guardar la fuente en GSettings")
            Gio.Settings.sync()
            confirmation = subprocess.run(
                ["gsettings", "get", "org.gnome.desktop.interface", "font-name"],
                check=True, timeout=5, capture_output=True, text=True,
            )
            persisted = GLib.Variant.parse(GLib.VariantType.new("s"), confirmation.stdout.strip(), None, None)
            if persisted.get_string() != font:
                raise ValueError("GSettings no guardó la fuente")
    except (OSError, ValueError, GLib.Error, subprocess.SubprocessError):
        settings.set_string("font-name", old_font)
        Gio.Settings.sync()
        for path in reversed(written):
            original, _updated, mode = pending[path]
            replace(path, original, mode)
        raise

    notices = []
    if css_path in pending:
        notices.append("Cierra todas las ventanas de Thunar y vuelve a abrirlo. Si sigue en segundo plano, usa thunar --quit cuando no haya operaciones en curso.")
    if any(path.name == "settings.ini" for path in pending) or old_font != font:
        notices.append("Si una aplicación GTK abierta conserva la fuente anterior, vuelve a abrirla.")
    if kitty_path in pending and shutil.which("kitty"):
        # Use Kitty's own process detection so CLI invocations never receive SIGUSR1.
        try:
            subprocess.run(
                ["kitty", "+runpy", "from kitty.utils import reload_conf_in_all_kitties; reload_conf_in_all_kitties()"],
                check=True, timeout=5, capture_output=True,
            )
        except (OSError, subprocess.SubprocessError):
            notices.append("Kitty: recarga la configuración con Ctrl+Mayús+F5.")
    return "\n".join(notices)


if __name__ == "__main__":
    try:
        args = sys.argv[1:]
        if args in (["font"], ["font", "--fallback"]):
            try:
                values = load()
            except ValueError:
                if args == ["font"]:
                    raise
                values = DEFAULTS
            print(font_name(values))
        elif len(sys.argv) == 3 and sys.argv[1] == "apply":
            print(apply(json.loads(sys.argv[2])))
        else:
            sys.exit("Uso: linuxpc_typography.py font [--fallback] | apply <json>")
    except (OSError, ValueError, GLib.Error, subprocess.SubprocessError) as error:
        sys.exit(str(error))
