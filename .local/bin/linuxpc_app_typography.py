"""Read and apply text sizes for Firefox, Chromium and ChatGPT."""

import configparser
from copy import deepcopy
import fcntl
import json
import os
from pathlib import Path
import re
import stat
import sys
import tomllib

sys.dont_write_bytecode = True
import linuxpc_typography as typography


FIREFOX_PREFS = {
    "page": "font.size.variable.x-western",
    "minimum": "font.minimum-size.x-western",
}
CHROMIUM_PREFS = {"page": "default_font_size", "minimum": "minimum_font_size"}
CHROMIUM_SCALES = (0, 75, 90, 100, 110, 125, 133, 150, 175, 200)
CHROMIUM_SCALE_FLAG = "--force-device-scale-factor"
CHROMIUM_SCALE_BLOCK = re.compile(
    rf"(?m)^# LinuxPC: escala de Chromium\n{CHROMIUM_SCALE_FLAG}=([0-9]+\.[0-9]{{2}})\n"
)
DEFAULTS = {
    "firefox": {"interface": 0, "page": 16, "minimum": 0},
    "chromium": {"scale": 0, "page": 16, "minimum": 0},
    "chatgpt": {"base": 14, "code": 12},
}
RANGES = {
    "firefox": {"interface": (0, 48), "page": (1, 48), "minimum": (0, 48)},
    "chromium": {"scale": (0, 200), "page": (1, 48), "minimum": (0, 48)},
    "chatgpt": {"base": (11, 16), "code": (8, 24)},
}
CHATGPT_KEYS = {"base": "sansFontSize", "code": "codeFontSize"}
START = "/* LinuxPC typography: Firefox */"
END = "/* End LinuxPC typography: Firefox */"
CSS_BLOCK = re.compile(
    rf"(?m)^{re.escape(START)}\n(?P<body>.*?)^{re.escape(END)}\n?", re.S
)
ORIGINALS = typography.STATE / "app-typography-originals.json"


def firefox_running(profile):
    try:
        pid = (profile / "lock").readlink().name.rsplit(":", 1)[1].lstrip("+")
        executable = (Path("/proc") / str(int(pid)) / "exe").readlink().name
    except (OSError, ValueError, IndexError):
        return False
    return executable in {"firefox", "firefox-bin", "firefox (deleted)"}


def firefox_profile():
    roots = (Path.home() / ".mozilla/firefox", typography.CONFIG / "mozilla/firefox")
    candidates = {}
    for root in roots:
        registry = configparser.ConfigParser(interpolation=None)
        registry.read(root / "profiles.ini", encoding="utf-8")
        defaults = {registry[section].get("Default") for section in registry if section.startswith("Install")}
        for section in registry:
            if not section.startswith("Profile"):
                continue
            entry = registry[section]
            if not entry.get("Path"):
                continue
            path = Path(entry["Path"])
            if entry.getboolean("IsRelative", fallback=True):
                path = root / path
            path = path.resolve()
            if (path / "prefs.js").is_file():
                candidates[path] = candidates.get(path, False) or entry["Path"] in defaults
    active = [path for path in candidates if firefox_running(path)]
    if len(active) == 1:
        return active[0]
    if len(active) > 1:
        raise ValueError("Hay varios perfiles de Firefox abiertos. Deja abierto solo el perfil que quieres ajustar.")

    recent = []
    for path in candidates:
        try:
            recent.append(((path / ".parentlock").stat().st_mtime_ns, path))
        except FileNotFoundError:
            continue
    recent.sort(reverse=True)
    if recent and (len(recent) == 1 or recent[0][0] > recent[1][0]):
        return recent[0][1]
    defaults = [path for path, default in candidates.items() if default]
    if len(defaults) == 1:
        return defaults[0]
    raise ValueError("No se pudo identificar el perfil de Firefox. Abre el perfil deseado y vuelve a abrir el panel.")


def chatgpt_config():
    return (Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex") / "config.toml").resolve()


def read(path):
    if path.is_symlink() or (path.exists() and not path.is_file()):
        raise ValueError(f"Se esperaba un archivo regular: {path}")
    try:
        return path.read_bytes().decode("utf-8")
    except FileNotFoundError:
        return ""


def pref_pattern(key, value_pattern):
    return re.compile(rf'(?m)^[ \t]*user_pref\("{re.escape(key)}",\s*({value_pattern})\);[ \t]*\r?$')


def firefox_files(profile):
    return profile / "prefs.js", profile / "chrome/userChrome.css"


def firefox_values(profile):
    prefs_path, css_path = firefox_files(profile)
    prefs, css = read(prefs_path), read(css_path)
    user_prefs = read(profile / "user.js")
    enabled = False
    for source in (prefs, user_prefs):
        found = pref_pattern("toolkit.legacyUserProfileCustomizations.stylesheets", "true|false").findall(source)
        if found:
            enabled = found[-1] == "true"

    editable = {"interface": enabled}
    values = {}
    for key, pref in FIREFOX_PREFS.items():
        pattern = pref_pattern(pref, r"\d+")
        overrides = pattern.findall(user_prefs)
        saved = overrides or pattern.findall(prefs)
        values[key] = int(saved[-1]) if saved else None
        editable[key] = not overrides

    block = CSS_BLOCK.search(css)
    size = re.search(r"font-size:\s*(\d+)px", block["body"]) if block else None
    values["interface"] = int(size[1]) if size else None
    return values, editable


def chatgpt_values(path):
    desktop = tomllib.loads(read(path)).get("desktop", {})
    if not isinstance(desktop, dict):
        raise ValueError("La configuración de ChatGPT no contiene una tabla [desktop] válida.")
    return {key: desktop.get(pref) for key, pref in CHATGPT_KEYS.items()}


def chromium_profile():
    data_dir = os.environ.get("CHROME_USER_DATA_DIR")
    config_dir = os.environ.get("CHROME_CONFIG_HOME") or typography.CONFIG
    root = Path(data_dir) if data_dir else Path(config_dir) / "chromium"
    registry = json.loads(read(root / "Local State") or "{}")
    name = registry.get("profile", {}).get("last_used") or "Default"
    if not isinstance(name, str) or not re.fullmatch(r"Default|Profile [0-9]+", name):
        raise ValueError("No se pudo identificar un perfil de Chromium compatible.")
    target = root / name
    if target.is_symlink() or not (target / "Preferences").is_file():
        raise ValueError("Abre el perfil de Chromium que quieres ajustar y vuelve a abrir el panel.")
    return target


def chromium_flags():
    path = typography.CONFIG / "chromium-flags.conf"
    flags = read(path)
    blocks = list(CHROMIUM_SCALE_BLOCK.finditer(flags))
    unmanaged = CHROMIUM_SCALE_BLOCK.sub("", flags)
    conflicting = any(
        CHROMIUM_SCALE_FLAG in line for line in unmanaged.splitlines()
        if not line.lstrip().startswith("#")
    )
    size = int(blocks[0][1].replace(".", "")) if len(blocks) == 1 else None
    return path, unmanaged, size, len(blocks) <= 1 and not conflicting


def chromium_values(profile):
    prefs = json.loads(read(profile / "Preferences"))
    fonts = prefs.get("webkit", {}).get("webprefs", {})
    _, _, scale, editable = chromium_flags()
    values = {key: fonts.get(pref) for key, pref in CHROMIUM_PREFS.items()}
    return values | {"scale": scale}, dict.fromkeys(values, True) | {
        "scale": editable and (scale is None or scale in CHROMIUM_SCALES)
    }


def registered_originals():
    return json.loads(read(ORIGINALS) or "{}")


def chromium_scale_original(originals, current):
    global_original = originals.get("global", {})
    if "scale" in global_original:
        return global_original["scale"]
    legacy = [profile["scale"] for profile in originals.values() if "scale" in profile]
    # An automatic baseline precedes any fixed scale captured by a later profile.
    if None in legacy:
        return None
    return next(iter(legacy), current)


def effective(app, values):
    return {key: DEFAULTS[app][key] if value is None else value for key, value in values.items()}


def inspect(app):
    if app == "firefox":
        target = firefox_profile()
        values, editable = firefox_values(target)
    elif app == "chromium":
        target = chromium_profile()
        values, editable = chromium_values(target)
    else:
        target = chatgpt_config()
        values = chatgpt_values(target)
        editable = dict.fromkeys(values, True)
    # A profile outside the tested input ranges remains readable.
    for key, value in effective(app, values).items():
        low, high = RANGES[app][key]
        editable[key] = editable[key] and type(value) is int and low <= value <= high
    originals = registered_originals().get(app, {})
    original = originals.get(str(target), {})
    if app == "chromium":
        original = original | {"scale": chromium_scale_original(originals, values["scale"])}
    return {
        "target": str(target),
        "values": effective(app, values),
        "original": effective(app, values | original),
        "editable": editable,
    }


def add_line(text, line):
    return text + ("" if not text or text.endswith("\n") else "\n") + line + "\n"


def update_firefox(profile, values):
    prefs_path, css_path = firefox_files(profile)
    changes = {}
    if values.keys() & FIREFOX_PREFS.keys():
        prefs = read(prefs_path)
        for key in values.keys() & FIREFOX_PREFS.keys():
            pattern = pref_pattern(FIREFOX_PREFS[key], r"\d+")
            value = values[key]
            if value is None:
                prefs = re.sub(pattern.pattern + r"\n?", "", prefs)
                continue
            line = f'user_pref("{FIREFOX_PREFS[key]}", {value});'
            if pattern.search(prefs):
                prefs = pattern.sub(line, prefs)
            else:
                prefs = add_line(prefs, line)
        changes[prefs_path] = prefs
    if "interface" in values:
        css = CSS_BLOCK.sub("", read(css_path))
        size = values["interface"]
        if size:
            css = add_line(css, f'''{START}
@-moz-document url("chrome://browser/content/browser.xhtml") {{
  #tabbrowser-tabs .tab-label,
  #urlbar-input,
  #urlbar-results,
  #searchbar input,
  #navigator-toolbox menubar,
  menupopup,
  #appMenu-popup {{
    font-size: {size}px !important;
  }}
}}
{END}''')
        changes[css_path] = css
    return changes


def update_chatgpt(path, values):
    text = read(path)
    expected = deepcopy(tomllib.loads(text))
    expected_desktop = expected.setdefault("desktop", {})
    table = re.search(r"(?m)^\[desktop\][ \t]*(?:#[^\r\n]*)?\r?$", text)
    if not table:
        if "desktop" in tomllib.loads(text):
            raise ValueError("La tabla de ChatGPT usa un formato distinto de [desktop].")
        text = add_line(text, "\n[desktop]")
        table = re.search(r"(?m)^\[desktop\]$", text)
    following = re.search(r"(?m)^[ \t]*\[", text[table.end():])
    end = table.end() + following.start() if following else len(text)
    body = text[table.end():end]
    for key, value in values.items():
        name = CHATGPT_KEYS[key]
        pattern = re.compile(rf"(?m)^([ \t]*{name}[ \t]*=[ \t]*)[0-9_]+([ \t]*)(?=#|\r?$)")
        found = pattern.search(body)
        if value is None:
            expected_desktop.pop(name, None)
        else:
            expected_desktop[name] = value
        if found and value is not None:
            body = pattern.sub(lambda match: match[1] + str(value) + match[2], body)
        elif found:
            line = re.compile(rf"(?m)^[ \t]*{name}[ \t]*=[^\r\n]*(?:\r?\n|$)")
            body = line.sub("", body)
        elif value is not None:
            body = add_line(body, f"{name} = {value}")
    if body and not body.startswith(("\r", "\n")):
        body = "\n" + body
    updated = text[:table.end()] + body + text[end:]
    if tomllib.loads(updated) != expected:
        raise ValueError("No se pudieron actualizar únicamente las claves de tipografía en [desktop].")
    return {path: updated}


def update_chromium(profile, values):
    changes = {}
    if values.keys() & CHROMIUM_PREFS.keys():
        path = profile / "Preferences"
        prefs = json.loads(read(path))
        fonts = prefs.setdefault("webkit", {}).setdefault("webprefs", {})
        for key in values.keys() & CHROMIUM_PREFS.keys():
            pref = CHROMIUM_PREFS[key]
            if values[key] is None:
                fonts.pop(pref, None)
            else:
                fonts[pref] = values[key]
        changes[path] = json.dumps(prefs, ensure_ascii=True, separators=(",", ":"))
    if "scale" in values:
        path, flags, _, editable = chromium_flags()
        if not editable:
            raise ValueError("Chromium ya tiene una escala configurada fuera del panel.")
        if scale := values["scale"]:
            flags = add_line(flags, f"# LinuxPC: escala de Chromium\n{CHROMIUM_SCALE_FLAG}={scale / 100:.2f}")
        changes[path] = flags
    return changes


def commit(changes):
    written = []
    try:
        for path, content in changes.items():
            current = read(path)
            if content == current:
                continue
            before = current.encode() if path.exists() else None
            mode = stat.S_IMODE(path.stat().st_mode) if before is not None else 0o600
            typography.replace(path, content.encode(), mode)
            written.append((path, before, mode))
    except (OSError, ValueError):
        for path, before, mode in reversed(written):
            typography.replace(path, before, mode)
        raise


def apply_to(app, target, requested):
    snapshot = inspect(app)
    if snapshot["target"] != str(target):
        raise ValueError("Cambió el perfil de la aplicación. Vuelve a abrir el panel.")
    if app == "firefox":
        current = firefox_values(target)[0]
    elif app == "chromium":
        current = chromium_values(target)[0]
    else:
        current = chatgpt_values(target)
    originals = registered_originals()
    app_originals = originals.setdefault(app, {})
    updates = {}
    for key, value in requested.items():
        if value == snapshot["values"][key]:
            continue
        low, high = RANGES[app][key]
        if (type(value) is not int or not low <= value <= high or not snapshot["editable"][key]
                or (app == "chromium" and key == "scale" and value not in CHROMIUM_SCALES)):
            raise ValueError("El tamaño solicitado ya no está disponible para este perfil.")
        if app == "chromium" and key == "scale":
            baseline = chromium_scale_original(app_originals, current[key])
            app_originals.setdefault("global", {})[key] = baseline
        else:
            baseline = app_originals.setdefault(str(target), {}).setdefault(key, current[key])
        updates[key] = baseline if value == effective(app, {key: baseline})[key] else value
    if updates:
        if app == "firefox":
            changes = update_firefox(target, updates)
        elif app == "chromium":
            changes = update_chromium(target, updates)
            if os.path.lexists(target.parent / "SingletonLock"):
                raise ValueError("Cierra Chromium por completo y vuelve a pulsar Aplicar.")
        else:
            changes = update_chatgpt(target, updates)
        commit({ORIGINALS: json.dumps(originals, ensure_ascii=False, indent=2) + "\n", **changes})


def apply(app, target, requested):
    typography.STATE.mkdir(parents=True, exist_ok=True)
    with (typography.STATE / "app-typography.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        if app == "firefox":
            if firefox_profile() != target:
                raise ValueError("Cambió el perfil activo de Firefox. Vuelve a abrir el panel.")
            if firefox_running(target):
                raise ValueError("Cierra Firefox por completo y vuelve a pulsar Aplicar.")
            with (target / ".parentlock").open("r+") as profile_lock:
                try:
                    fcntl.lockf(profile_lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
                except BlockingIOError as error:
                    raise ValueError("Cierra Firefox por completo y vuelve a pulsar Aplicar.") from error
                apply_to(app, target, requested)
        else:
            apply_to(app, target, requested)


if __name__ == "__main__":
    try:
        _, app, path, payload = sys.argv
        apply(app, Path(path), json.loads(payload))
    except (OSError, ValueError, KeyError, configparser.Error) as error:
        sys.exit(str(error))
