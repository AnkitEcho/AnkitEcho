# Editing your profile

- Edit `assets/profile.json` to change the terminal fields and section headings.
- Edit `assets/portrait-ascii.txt` to change the original ASCII portrait. The renderer scales it to fit the panel.
- Run `python scripts/render_profile.py` from the repository root to regenerate `assets/terminal-profile.svg`. Python 3 is the only dependency.
- Edit `README.md` directly for links, projects and the plain-text description.
- The original panda image remains available at `assets/panda-profile.png` if you want to use it later.

You can also edit the SVG directly. Regenerating it overwrites those edits. If you change the amount of profile text substantially, adjust the canvas size and spacing in the renderer to keep everything visible.

Commit the updated README and assets to the default branch of your public `AnkitEcho/AnkitEcho` repository to publish the profile.
