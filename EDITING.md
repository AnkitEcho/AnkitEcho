# Editing the Night Lab profile

## Text and links

Edit `README.md` directly to change your introduction, skills, links and sections. GitHub renders Markdown and a limited subset of HTML.

## Banner and project cards

Edit `assets/lab-config.json` to change the banner text and project cards. Run the following from the repository root with Python 3 installed.

```sh
python scripts/render_banner.py
```

The script writes `assets/night-lab.svg` and numbered `assets/project-*.svg` files. It uses only the Python standard library. The drawing and colors are editable in `scripts/render_banner.py` or directly in the SVG files. Direct SVG edits will be overwritten when you regenerate.

If you change a project URL, add a project or reorder cards, update the linked images in the **Selected projects** section of `README.md` to match the JSON order. Remove unused numbered SVG files when removing cards.

## Portrait

Replace `assets/panda-profile.png` with your preferred image, keeping the filename or updating the image path and alt text in `README.md`.

## Activity graph

The expandable graph uses the public `github-readme-activity-graph.vercel.app` service. It requires that service to be available. The link below it opens your GitHub profile directly. You can remove the graph's `<details>` block if you prefer to use GitHub alone.

## Publish

GitHub displays the README from the public repository named `AnkitEcho/AnkitEcho`. Commit the README and assets together to its default branch. No workflow or secret is required for the local artwork.
