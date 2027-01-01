# play! themes

The list play!'s **Theme > Share > Themes online** reads.

- `index.json` lists every theme, newest first is fine (play! sorts by `added`):

```json
[
  {"file": "themes/neon-nights.playtheme", "name": "Neon Nights", "by": "Breaded Games",
   "about": "Pink and blue, with a big logo on the left.", "added": "2027-01-01",
   "kinds": ["full", "details"]}
]
```

- `file` must be inside `themes/` and end in `.playtheme` (letters, numbers, spaces, `-`, `_`, `.` and brackets).
- `kinds` says which pages its built looks are for: full, poster, details, live, search, gameFull, gamePoster, gameDetails. Leave it `[]` for a theme with no built looks.
- To add one: put the `.playtheme` file in `themes/`, add its line to `index.json`, and commit.

## Uploads (free, no server)
1. In play!, Theme > Share > Themes online > **Upload a theme** saves the theme as a `.playtheme.txt` file in Downloads and opens this repository's **Send a theme** form with its name filled in.
2. The sender drags the file into the form and presses Submit (they need a free GitHub account).
3. You look at it. To put it up, add the label **approved** to the issue. The workflow in `.github/workflows/add-theme.yml` saves it in `themes/`, adds it to `index.json`, and closes the issue. To turn one down, just close it.

**One-time setup:**
- Make this repository public.
- Create a label called `approved` (Issues > Labels > New label).
- Under Settings > Actions > General, set "Workflow permissions" to "Read and write".
