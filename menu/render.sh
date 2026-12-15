#!/bin/bash
set -e
cd /workspace/sasha-invite/menu
python3 build.py local
for L in ru en; do
google-chrome --headless=new --no-sandbox --disable-gpu --hide-scrollbars --allow-file-access-from-files --force-device-scale-factor=2 --window-size=800,1131 --virtual-time-budget=4000 --screenshot=/workspace/sasha-invite/menu/menu-$L.png "file:///workspace/sasha-invite/menu/card-$L.local.html" 2>/dev/null
google-chrome --headless=new --no-sandbox --disable-gpu --allow-file-access-from-files --no-pdf-header-footer --virtual-time-budget=4000 --print-to-pdf=/workspace/sasha-invite/menu/menu-$L.pdf "file:///workspace/sasha-invite/menu/card-$L.local.html" 2>/dev/null
python3 -c "from PIL import Image; im=Image.open('menu-$L.png'); print('$L', im.size)"
pdfinfo menu-$L.pdf | grep -E 'Pages|Page size'
done
