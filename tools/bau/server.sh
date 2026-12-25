#!/bin/bash
# Testserver für diese Arbeitskopie auf $PORT
P=${PORT:-8766}; curl -s -o /dev/null http://127.0.0.1:$P/ || { setsid nohup python3 -m http.server $P >/dev/null 2>&1 & sleep 1; }
