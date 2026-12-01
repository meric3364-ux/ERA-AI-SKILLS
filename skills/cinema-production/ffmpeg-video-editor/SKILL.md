---
name: ffmpeg-video-editor
description: "Trim, join and transcode media with FFmpeg and verify the exported streams."
---

# FFmpeg

## Access

Use FFmpeg and FFprobe locally and check the formats supported by the installed build. Check the current upstream instructions before setup. If a prerequisite is unavailable, report it and complete the parts that can be verified with the available tools.

## Workflow

1. Inspect the source with ffprobe. Translate user timestamps into cut points and choose stream copy for compatible cuts or encode when precise boundaries or normalization are needed.
2. Verify duration, stream layout and audio sync in the export. Play across joins and check the first and last frames.

[Upstream documentation](https://ffmpeg.org/documentation.html)
