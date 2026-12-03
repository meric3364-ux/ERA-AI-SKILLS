---
name: openfilm-production
description: "Build, edit, preview and render OpenFilm projects, from storyboards and film.html timelines to video delivery."
---

# OpenFilm production

1. Identify the project folder, target frame size, duration, audio and captions, and expected delivery files. For an existing film, read its current `film.html` and preserve the user's timeline edits and locked tracks.
2. Use OpenFilm 0.5.2 for the ERA workflow. Run `openfilm --version` and `openfilm doctor`. With Node.js 22.2+ and FFmpeg, use `npx -y openfilm@0.5.2` when the CLI is missing. Read the official [film](https://github.com/openfilm/openfilm/blob/8ab695b07a836925ce950fb658fde206bcc16388/plugins/film/skills/film/SKILL.md), [media](https://github.com/openfilm/openfilm/blob/8ab695b07a836925ce950fb658fde206bcc16388/plugins/media/skills/media/SKILL.md), or [canvas](https://github.com/openfilm/openfilm/blob/8ab695b07a836925ce950fb658fde206bcc16388/plugins/canvas/skills/canvas/SKILL.md) instructions for the work at hand.
3. Build or revise the `film.html` timeline with relative media paths. For code-driven shots, make `window.film.frame(t)` deterministic. Use separate audio clips for dialogue, music and sound effects, and review caption timing against the spoken audio.
4. Use `openfilm open` for interactive edits or `openfilm look` from the project folder for visual review. Render a short range with `openfilm render 0-2` when the film runs at least two seconds. Check picture, timing and audio before rendering the requested output.
5. Keep the source project with its media for revisions. Deliver the checked video and its frame size, duration and any intentionally omitted assets. For an OpenMontage project, hand the rendered shot and its timing to the final edit and keep the OpenFilm source with the shot's production files.

Existing media and local rendering can run without a media-generation account. Use configured services for newly generated assets when the project calls for them.
