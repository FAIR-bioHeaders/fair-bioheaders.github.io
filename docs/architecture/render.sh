#!/bin/sh
# Make the images of /how-it-works/ from their text. Needs Node and Chrome;
# MMDC names an installed Mermaid CLI, CHROME another browser.
set -e
cd "$(dirname "$0")"
out=../../images/architecture
browser=$(mktemp)
trap 'rm -f "$browser"' EXIT
printf '{"executablePath":"%s"}' "${CHROME:-/usr/bin/google-chrome}" > "$browser"
for name in family file-life inside result; do
  ${MMDC:-npx --yes @mermaid-js/mermaid-cli@11.17.1} -q -p "$browser" -b white -s 2 -i $name.mmd -o $out/$name.png
done
python3 - <<'PY'
import hashlib, json
from pathlib import Path
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
names = ("family", "file-life", "inside", "result")
made = {n: [sha(f"{n}.mmd"), sha(f"../../images/architecture/{n}.png")] for n in names}
Path("made-from.json").write_text(json.dumps(made, indent=2) + "\n")
PY
