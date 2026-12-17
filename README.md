# Coffee N Calculus — Animations

Source code for the animations in the [Coffee N Calculus](https://www.youtube.com/@CoffeeNCalculus) YouTube videos.
Every video description links to its script here, so you can run it, pause it, and change it yourself.

## Layout

```
videos/
  <video-name>/
    <video_name>.py     # the script; each Scene class is one section of the video
```

## Run a script yourself

1. Install [Manim Community Edition](https://docs.manim.community/en/stable/installation.html) (v0.19 or newer) and a LaTeX distribution (MiKTeX, MacTeX or TeX Live).
2. Render a scene:

```bash
manim -pql videos/<video-name>/<video_name>.py SceneName    # quick, low-quality preview
manim -qk  videos/<video-name>/<video_name>.py SceneName    # 4K, as in the video
```

Colors, timings and other settings sit at the top of each file, so they're easy to tweak.

## Videos

| Video | Script |
|---|---|
| *coming soon* | |
