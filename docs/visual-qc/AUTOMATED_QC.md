# Automated video QC (Phase 1)

pipeline/visual_qc.py is a dependency-light render-artifact screening tool for both channels.

## Run

```bash
python pipeline/visual_qc.py path/to/render.mp4 --sample-interval 2 --json-out qc-report.json
python pipeline/visual_qc.py path/to/short.mp4 --expect-width 1080 --expect-height 1920 --strict
```

Requires ffprobe and ffmpeg on PATH. With `--ocr`, it also requires Tesseract (`tesseract-ocr`). It checks video/audio stream presence, duration, dimensions, codec and frame rate; evenly spaced grayscale samples; near-black samples and identical adjacent samples (possible freeze/hold indicators); optional expected dimensions; and optional OCR word boxes near the frame edges.

Warnings are review prompts, not automatic rejection. An identical sampled frame can be an intentional hold. OCR near-edge text is a safe-area warning, not proof that text is clipped; inspect the actual frame. The JSON report records sample timestamps, OCR boxes and measurable signals. Sampling is capped at 120 frames spread across the video.

## Important limitations

This first pass does not determine whether text is semantically correct, whether the image matches the narration, whether characters remain consistent, whether narration is synchronized, whether composition is attractive, or whether claims are factual. OCR only flags detected word boxes near the edge; it can miss text or produce false positives. Scene/vision analysis, audio alignment and human review remain separate.

## Acceptance usage

Run against every available, correctly identified MP4. Save the JSON report beside the artifact review record. Never mark a baseline episode complete from metadata alone; verify artifact-to-manifest identity and inspect representative frames.
