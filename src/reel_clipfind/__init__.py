"""reel-clipfind — rank the best clip windows in a long video from its transcript.

Heuristic ranking only: hook, emotion, value, shareability, scored from
the transcript text itself. No transcription, no network, no key.
"""
from .clipfind import find_clips, score_text

__all__ = ["find_clips", "score_text"]
__version__ = "0.1.0"
