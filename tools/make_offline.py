# Usage: python3 make_offline.py three.min.js  (r128 build)
import re
import sys

if len(sys.argv) < 2:
    raise SystemExit("Usage: python3 make_offline.py <path-to-three.min.js>")

html_path = "Ridex4ever-3D_1.4a.html"
js_path = sys.argv[1]

with open(html_path, "r", encoding="utf-8") as f:
    html = f.read()

with open(js_path, "r", encoding="utf-8") as f:
    js = f.read()

if len(js) < 10000:
    raise RuntimeError(
        f"{js_path} is only {len(js)} bytes — check that it downloaded properly."
    )

# Prevent accidental early termination of the inline script block
safe_js = js.replace("</script", "<\\/script")

# Remove external CDN preload/script tags for three.min.js if present
html = re.sub(r"<link[^>]*three\.min\.js[^>]*>\s*", "", html)
html = re.sub(r"<script[^>]*three\.min\.js[^>]*></script>\s*", "", html)

# Inject Three.js right before the first <script...> tag (even if it has attributes)
updated_html, count = re.subn(
    r"<script(\b[^>]*)?>",
    lambda m: f"<script>{safe_js}</script>\n<script{m.group(1) or ''}>",
    html,
    count=1,
)

if count == 0:
    raise RuntimeError("Could not find a <script> tag in Ridex4ever-3D_1.4a.html.")

out_path = "Ridex4ever-3D_1.4a_offline.html"
with open(out_path, "w", encoding="utf-8") as f:
    f.write(updated_html)

print(f"ok: bundled {len(js)} bytes into {out_path}")
