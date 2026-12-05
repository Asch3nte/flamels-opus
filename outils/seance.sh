#!/usr/bin/env bash
# Ouvre un terminal dans le dépôt et y lance Claude Code sur /seance.
# Appelé par le bouton « Séance » d'Obsidian (Linux) : directement, ou via le
# lien flamels-opus-seance:// quand Obsidian est en flatpak (voir
# outils/installer_seance.sh). Fonctionne aussi seul : ./outils/seance.sh
cd "$(dirname "$(readlink -f "$0")")/.." || exit 1
CMD="cd '$PWD' && claude '/seance'; exec bash"
for t in ptyxis gnome-terminal kgx konsole xfce4-terminal alacritty kitty xterm x-terminal-emulator; do
  command -v "$t" >/dev/null || continue
  case "$t" in
    ptyxis|gnome-terminal|kgx) exec "$t" -- bash -lc "$CMD" ;;
    xfce4-terminal)            exec "$t" -x bash -lc "$CMD" ;;
    *)                         exec "$t" -e bash -lc "$CMD" ;;
  esac
done
notify-send "Flamel's Opus" "Aucun terminal trouvé : lance « claude /seance » dans $PWD" 2>/dev/null
