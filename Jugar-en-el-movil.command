#!/bin/bash
# Sirve solo la carpeta dist a la red local, mientras esta ventana siga abierta.
cd "$(dirname "$0")" || exit 1
PUERTO=8137
IP=$(ipconfig getifaddr en0 || ipconfig getifaddr en1)
if [ -z "$IP" ]; then
  echo "Este Mac no está conectado a la wifi."
  exit 1
fi
echo
echo "  Con el móvil en la misma wifi, abre:"
echo
echo "    http://$IP:$PUERTO/mambolas.html"
echo
echo "  Para dejar de compartirlo, cierra esta ventana."
exec python3 -m http.server "$PUERTO" --bind "$IP" --directory dist
