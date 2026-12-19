"""AI NEWS FACTORY — Modular Production Render Engine.

Provides automated synthesis, subtitle authoring, asset registration,
Playwright+FFmpeg unified rendering, and render validation.
"""

from __future__ import annotations

_LAZY_MAP = {
    "AudioEngine": ".audio",
    "SubtitleEngine": ".subtitles",
    "AssetEngine": ".assets",
    "VideoCompositor": ".compositor",
    "RenderValidator": ".validate_render",
    "RenderPipeline": ".render_pipeline",
}


def __getattr__(name: str):
    if name in _LAZY_MAP:
        import importlib
        mod = importlib.import_module(_LAZY_MAP[name], __name__)
        return getattr(mod, name)
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")


__all__ = list(_LAZY_MAP.keys())
