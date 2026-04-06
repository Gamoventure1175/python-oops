from typing import Iterator


class MediaPlayer:
    """Allows the behavior to play a media file"""

    def play(self, file: Iterator[str]) -> str:
        return next(file)

    def reverse(self, file: Iterator[str]) -> str:
        return next(file)
