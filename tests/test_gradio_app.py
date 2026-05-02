"""Smoke da UI Gradio (grupo ``ui`` opcional)."""

import pytest


def test_gradio_app_defines_launch() -> None:
    pytest.importorskip("gradio")
    from yt_audio_dl import gradio_app

    assert hasattr(gradio_app, "launch")
    assert callable(gradio_app.launch)
