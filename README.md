# AI Interior Design Workflow

An AI-assisted workflow for interior designers, built around one rule: **AI may help with color and drafts, but structure, labels, quantities, and final delivery must be verifiable.**

I am an independent interior designer working with CAD, SketchUp, and D5. This project documents the multi-agent workflow I use to move from drawings to client-ready material without letting a generative model silently change a floor plan.

## What it does

- Splits design work across nine specialist AI roles: project management, layout, rendering, materials, budgeting, construction drawings, client communication, review, and soft furnishings.
- Converts black-and-white CAD floor plans into clean colored plans.
- Keeps walls, doors, windows, room divisions, and furniture positions unchanged during AI colorization.
- Removes all text from the AI-generated base image, then adds bilingual room labels programmatically for exact wording and placement.
- Verifies every room by cropping and enlarging it against the source drawing before delivery.
- Delays quantity take-off and budgeting until ceiling, floor, and wall-elevation drawings are all available.

## Colored floor-plan pipeline

1. Export the CAD plan as an image.
2. Ask the image model to colorize it with **zero structural changes and zero text**.
3. Compare the result room by room with the source drawing.
4. Add Chinese/English labels with `scripts/label_plan.py`.
5. Crop, enlarge, and inspect every room again before delivery.

This separation exists because image models frequently garble Chinese text, swap room names, or move labels. Programmatic labels make the final text deterministic.

## Label script

Install Pillow, prepare a JSON file with label coordinates, then run:

```bash
python3 scripts/label_plan.py input.png output.png labels.json
```

Example `labels.json`:

```json
[
  {"x": 420, "y": 310, "zh": "客厅", "en": "Living Room"},
  {"x": 760, "y": 280, "zh": "厨房", "en": "Kitchen"}
]
```

Coordinates are pixel positions in the input image. Font paths can be overridden with `--font-regular` and `--font-bold`.

## Design principles

- Ask for material size, finish, gloss, and tone before changing a finish.
- Never overwrite a good version; every revision gets a new filename.
- Swap furniture only from a supplied product image, never from an invented brand description.
- A review role is not the final check: the person delivering the work verifies it personally.
- Report known flaws instead of claiming an image is finished before zoomed inspection.

## Status

Actively used and refined in real interior-design work. The next step is connecting the workflow to Grok Build, the Grok API, and Grok Bot for drawing review, label placement assistance, and client-facing summaries while keeping deterministic checks in code.
