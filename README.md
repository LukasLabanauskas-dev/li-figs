# li-figs

Public image and PDF assets for LinkedIn posts (figures, carousels).

Convention: figs/YYYY-MM-DD/descriptive-name.ext
Serve via: https://raw.githubusercontent.com/LukasLabanauskas-dev/li-figs/main/figs/...

ASSETS ONLY. No strategy, queue, or draft content ever lands here.

## Image fetch
Push `requests/<name>.json` with `{"url": "https://cdn.openart.ai/...", "out": "figs/YYYY-MM-DD/name"}`.
An automatic job saves `<out>.jpg` (full size) and `<out>-preview.jpg` (small copy for review), then moves the request to `requests/done/` with its status.
