#!/usr/bin/env bash
# Rice Liquid Glass para KDE Plasma 6 — aplicador/restaurador.
set -euo pipefail
umask 077

bundle="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)"
mode="${1:---aplicar}"

usage() {
    cat <<'HELP'
Uso: bash aplicar-rice.sh [MODO]

  --verificar              confere o pacote e a versão do Plasma
  --aplicar                aplica o visual e instala o que faltar
  --sem-pacotes            aplica apenas o visual, sem instalar nada
  --restaurar DIRETORIO    volta ao visual anterior a partir do backup

O modo padrão é --aplicar.
HELP
}

case "$mode" in
    --help|-h) usage; exit 0 ;;
    --verificar|--aplicar|--sem-pacotes|--restaurar) ;;
    *) usage >&2; exit 2 ;;
esac

[[ $EUID -ne 0 ]] || { echo 'Execute com o seu usuário gráfico, sem sudo.' >&2; exit 1; }
cd "$bundle"

if [[ -f SHA256SUMS ]]; then
    sha256sum -c SHA256SUMS
fi

if command -v plasmashell >/dev/null; then
    version="$(plasmashell --version)"
else
    version="Plasma ausente"
fi
printf '%s\n' "$version"
[[ "$version" =~ 6\.([0-9]+) ]] && (( BASH_REMATCH[1] >= 8 )) ||
    { echo 'Este layout requer KDE Plasma 6.8 ou mais recente da série 6.' >&2; exit 1; }

if [[ "$mode" == --verificar ]]; then
    xz -t visual.tar.xz
    tar -tJf visual.tar.xz | awk '/vidro-liquid-rounded\/metadata.json|TaskIconBox.qml/ {print}'
    exit 0
fi

if [[ "$mode" == --aplicar ]]; then
    packages=()
    # Só o essencial para o visual: gerenciador de arquivos, terminal e editor.
    if command -v pacman >/dev/null; then
        manager=(pacman -S --needed)
        for app in dolphin konsole kate; do
            command -v "$app" >/dev/null || packages+=("$app")
        done
    elif command -v apt-get >/dev/null; then
        manager=(apt-get install)
        for app in dolphin konsole kate; do
            command -v "$app" >/dev/null || packages+=("$app")
        done
    elif command -v dnf >/dev/null; then
        manager=(dnf install)
        for app in dolphin konsole kate; do
            command -v "$app" >/dev/null || packages+=("$app")
        done
    elif command -v zypper >/dev/null; then
        manager=(zypper install)
        for app in dolphin konsole kate; do
            command -v "$app" >/dev/null || packages+=("$app")
        done
    fi
    if (( ${#packages[@]} )); then
        echo "Instalando: ${packages[*]}"
        if ! sudo "${manager[@]}" "${packages[@]}"; then
            echo 'Alguns itens não puderam ser instalados. Continuando só com o visual.' >&2
        fi
    fi
fi

dbus=qdbus6
command -v "$dbus" >/dev/null || dbus=qdbus-qt6
activity="$("$dbus" org.kde.ActivityManager /ActivityManager/Activities CurrentActivity)"
[[ "$activity" =~ ^[[:xdigit:]-]{36}$ ]] || { echo 'Abra uma sessão do Plasma antes de aplicar.' >&2; exit 1; }

python3 "$bundle/visual.py" "$mode" "$activity" "${2:-}"
