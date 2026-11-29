"""Replace <!-- video: NAME | description --> placeholders in docs/**/*.md with the player markup.

    python tools/embed_videos.py          # idempotent; run after adding or renaming videos

Videos live in docs/videos/NAME.mp4 with a NAME.jpg poster (recorded by videos/record.py).
Paths are relative to the built page: MkDocs serves docs/a/b.md at /a/b/, so it climbs depth+1 levels.
"""
import re
from pathlib import Path

DOCS = Path(__file__).resolve().parent.parent / "docs"
CAPTIONS = {'sign-up': 'Creating an Argus account', 'add-linux-server': 'Adding a Linux server, from install command to first data', 'tour-dashboard': 'A tour of the fleet ledger, a server page and logs', 'incidents': 'Working an incident: acknowledge, snooze, resolve', 'alert-rules': 'Alert rules: presets and your own rules', 'monitoring-setup': 'Discovered services and the Monitoring setup panel', 'invite-teammate': 'Inviting a teammate and choosing their role'}
PAT = re.compile(r"<!--\s*video:\s*([a-z0-9-]+)\s*\|\s*(.*?)\s*-->")

for md in DOCS.rglob("*.md"):
    text = md.read_text()
    rel = md.relative_to(DOCS)
    depth = len(rel.parts) - 1 + (0 if rel.name == "index.md" else 1)
    up = "../" * depth
    def figure(m):
        name, desc = m.group(1), m.group(2)
        if not (DOCS / "videos" / f"{name}.mp4").exists():
            return m.group(0)  # not recorded yet: keep the (invisible) placeholder, no broken player
        caption = CAPTIONS.get(name, desc.rstrip("."))
        return (f'<figure class="argus-video"><video controls preload="none" poster="{up}videos/{name}.jpg" '
                f'src="{up}videos/{name}.mp4"></video><figcaption>{caption}</figcaption></figure>')
    new = PAT.sub(figure, text)
    if new != text:
        md.write_text(new)
        print("embedded:", rel)
