"""Install or restore a user-local Plasma appearance snapshot."""
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile

mode, activity, restore_path = sys.argv[1:]
home = Path.home()
config = Path(os.getenv("XDG_CONFIG_HOME") or home / ".config")
data = Path(os.getenv("XDG_DATA_HOME") or home / ".local/share")
state = Path(os.getenv("XDG_STATE_HOME") or home / ".local/state") / "rice-liquid-glass"
for folder in (config, data, state):
    if not folder.is_absolute():
        raise SystemExit("Os caminhos XDG precisam ser absolutos.")
state.mkdir(parents=True, exist_ok=True)

def command(*args, check=True):
    return subprocess.run(args, check=check)

def exists(path):
    return path.exists() or path.is_symlink()

def copy(source, target):
    target.parent.mkdir(parents=True, exist_ok=True)
    if source.is_symlink():
        target.symlink_to(os.readlink(source))
    elif source.is_dir():
        shutil.copytree(source, target, symlinks=True)
    else:
        shutil.copy2(source, target)

def move(source, target):
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.move(source, target)

def prune(paths):
    """Remove só diretórios vazios dentro de config/data, nunca a raiz."""
    roots = {config.resolve(), data.resolve()}
    candidates = set()
    for path in paths:
        for parent in path.resolve().parents:
            if parent in roots:
                break
            if not any(root in parent.parents for root in roots):
                break
            candidates.add(parent)
    for folder in sorted(candidates, key=lambda item: len(item.parts), reverse=True):
        try:
            folder.rmdir()
        except OSError:
            pass

def restore(backup, targets):
    discarded = Path(tempfile.mkdtemp(prefix="apos-rice-", dir=state))
    touched = []
    for number, path, existed in reversed(targets):
        saved = backup / str(number)
        if existed and not exists(saved):
            continue
        if exists(path):
            move(path, discarded / str(number))
        if existed:
            copy(saved, path)
        touched.append(path)
    prune(touched)

def targets_for(stage):
    for path in sorted((stage / ".config").iterdir()):
        if path.name.startswith("gtk-") and path.is_dir():
            for item in sorted(path.iterdir()):
                yield item, config / path.name / item.name
        else:
            yield path, config / path.name
    stage_data = stage / ".local/share"
    for root in ("icons", "aurorae/themes", "plasma/plasmoids", "plasma/desktoptheme",
                 "color-schemes", "wallpapers", "dolphin/view_properties/global"):
        folder = stage_data / root
        if folder.is_dir():
            for path in sorted(folder.iterdir()):
                yield path, data / root / path.name

def update_templates(stage):
    for path in (stage / ".config").iterdir():
        if path.is_file():
            content = path.read_text()
            for old, new in {
                "__RICE_ACTIVITY__": activity, "__RICE_HOME__": str(home),
                "__RICE_DATA__": str(data),
            }.items():
                content = content.replace(old, new)
            path.write_text(content)

def desktop_shortcuts(stage):
    if not shutil.which("xdg-user-dir"):
        return
    result = subprocess.check_output(["xdg-user-dir", "DESKTOP"], text=True).strip()
    desktop = Path(result)
    if not desktop.is_dir() or desktop == home or not desktop.is_absolute():
        return
    links = stage / "shortcuts"
    links.mkdir()
    for key, label in (("DOCUMENTS","Documentos"), ("DOWNLOAD","Downloads"),
                       ("MUSIC","Músicas"), ("PICTURES","Imagens"), ("VIDEOS","Vídeos")):
        target = Path(subprocess.check_output(["xdg-user-dir", key], text=True).strip())
        if target.is_dir() and target != home and target != desktop:
            (links / label).symlink_to(target)
    for name in ("org.kde.dolphin.desktop", "org.kde.kate.desktop", "org.kde.konsole.desktop",
                 "org.kde.gwenview.desktop", "org.kde.spectacle.desktop", "systemsettings.desktop"):
        for folder in (data / "applications", Path("/usr/share/applications"),
                       Path("/var/lib/flatpak/exports/share/applications")):
            target = folder / name
            if target.is_file():
                (links / name).symlink_to(target)
                break
    disk = links / "Disco interno.desktop"
    disk.write_text("[Desktop Entry]\nType=Link\nName=Disco interno\nURL=file:///\nIcon=drive-harddisk\n")
    media = Path("/run/media") / home.name
    if media.is_dir() and shutil.which("mountpoint"):
        for mount in media.iterdir():
            if command("mountpoint", "-q", "--", str(mount), check=False).returncode == 0:
                label = re.sub(r"[^\w .-]", "_", mount.name)
                shortcut = links / f"{label}.desktop"
                if not exists(shortcut):
                    shortcut.write_text(f"[Desktop Entry]\nType=Link\nName={label}\nURL={mount.as_uri()}\nIcon=drive-removable-media-usb\n")
    for source in sorted(links.iterdir()):
        target = desktop / source.name
        if not exists(target):
            yield source, target

service = ("systemctl", "--user")
if mode == "--restaurar":
    backup = Path(restore_path).expanduser().resolve()
    if backup.parent != state.resolve() or not (backup / "manifest.json").is_file():
        raise SystemExit(f"Indique um backup criado em {state}.")
    records = json.loads((backup / "manifest.json").read_text())
    targets = [(number, Path(path), existed) for number, path, existed in records]
    command(*service, "stop", "plasma-plasmashell.service")
    try:
        restore(backup, targets)
    finally:
        command(*service, "start", "plasma-plasmashell.service")
    print("Backup restaurado. Entre novamente na sessão para recarregar todos os aplicativos.")
    raise SystemExit

with tempfile.TemporaryDirectory(prefix="conteudo-", dir=state) as temporary:
    stage = Path(temporary)
    with tarfile.open(Path(__file__).with_name("visual.tar.xz"), "r:xz") as archive:
        archive.extractall(stage, filter="data")
    update_templates(stage)
    entries = [*targets_for(stage), *desktop_shortcuts(stage)]
    backup = Path(tempfile.mkdtemp(prefix="antes-rice-", dir=state))
    records = [(number, target, exists(target)) for number, (_, target) in enumerate(entries)]
    (backup / "manifest.json").write_text(json.dumps([
        (number, str(path), existed) for number, path, existed in records
    ], indent=2))
    command(*service, "stop", "plasma-plasmashell.service")
    applied = []
    try:
        for (source, target), record in zip(entries, records):
            number, _, existed = record
            if existed:
                move(target, backup / str(number))
            applied.append(record)
            copy(source, target)
    except BaseException:
        restore(backup, applied)
        raise
    finally:
        command(*service, "start", "plasma-plasmashell.service")
    print(f"Backup do visual anterior: {backup}")
    print("Saia e volte à sessão para recarregar cursor, efeitos e aplicativos já abertos.")
