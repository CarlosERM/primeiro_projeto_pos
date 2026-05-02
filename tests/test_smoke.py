"""Smoke tests: ambiente pytest e import do pacote instalável."""


def test_import_yt_audio_dl() -> None:
    """Garante que o pacote ``yt_audio_dl`` está resolvível no PYTHONPATH."""
    import yt_audio_dl

    assert hasattr(yt_audio_dl, "main")
    assert callable(yt_audio_dl.main)
