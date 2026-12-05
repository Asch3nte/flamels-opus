#!/usr/bin/env bash
# Linux, une fois : déclare le lien flamels-opus-seance:// pour que le bouton
# « Séance » d'Obsidian (en flatpak, sans accès au reste du système) puisse
# lancer outils/seance.sh. Inutile sous macOS et Windows.
set -e
D="$(cd "$(dirname "$(readlink -f "$0")")/.." && pwd)"
A="$HOME/.local/share/applications"; mkdir -p "$A"
cat > "$A/flamels-opus-seance.desktop" <<DESK
[Desktop Entry]
Type=Application
Name=Flamel's Opus — séance Claude
Exec=$D/outils/seance.sh %u
Icon=$D/images/icone/flamels-opus_256.png
NoDisplay=true
MimeType=x-scheme-handler/flamels-opus-seance;
DESK
chmod +x "$D/outils/seance.sh"
xdg-mime default flamels-opus-seance.desktop x-scheme-handler/flamels-opus-seance
update-desktop-database "$A" 2>/dev/null || true
echo "Lien flamels-opus-seance:// installé → $D/outils/seance.sh"
