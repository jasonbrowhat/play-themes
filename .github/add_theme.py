# Reads an approved "Send a theme" issue: downloads its file, checks it's a play! theme, saves it
# in themes/, and adds its line to index.json.
import datetime, json, os, re, sys, urllib.request

body = os.environ.get("BODY", "")
num = os.environ.get("NUM", "0")

def field(label):
    m = re.search(r"###\s*" + re.escape(label) + r"\s*\n+(.*?)(?=\n###|\Z)", body, re.S)
    v = (m.group(1).strip() if m else "")
    return "" if v == "_No response_" else v

name = field("Theme name")[:60] or "Theme"
by = field("Made by")[:60]
about = field("About it")[:300]
links = re.findall(r"https://github\.com/(?:user-attachments/files|[\w.-]+/[\w.-]+/files)/\d+/[^\s)\]]+", field("The theme file"))
if not links:
    sys.exit("No file in the issue.")
req = urllib.request.Request(links[0], headers={"User-Agent": "play-themes"})
data = urllib.request.urlopen(req, timeout=60).read(40 * 1024 * 1024 + 1)
if len(data) > 40 * 1024 * 1024:
    sys.exit("The file is too big (over 40 MB).")
j = json.loads(data.decode("utf-8"))
if not isinstance(j, dict) or "playtheme" not in j:
    sys.exit("That isn't a play! theme.")
j["name"], j["by"] = name, by  # what the list says is what the file says

slug = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-") or "theme"
path = f"themes/{slug}-{num}.playtheme"
os.makedirs("themes", exist_ok=True)
with open(path, "w", encoding="utf-8") as f:
    json.dump(j, f, ensure_ascii=False, indent=1)

kinds = sorted({l.get("kind") for l in (j.get("built") or {}).get("looks", []) if isinstance(l, dict) and l.get("kind")})
idx = json.load(open("index.json", encoding="utf-8")) if os.path.exists("index.json") else []
idx = [x for x in idx if x.get("file") != path]
idx.insert(0, {"file": path, "name": name, "by": by, "about": about, "added": datetime.date.today().isoformat(), "kinds": kinds, "size": len(data)})
with open("index.json", "w", encoding="utf-8") as f:
    json.dump(idx, f, ensure_ascii=False, indent=1)
print("Added", path)
