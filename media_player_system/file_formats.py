from abc import ABC
from typing import Iterator


class UnSupportedFileFormat(Exception):
    pass


class UnplayableFile(Exception):
    pass


class AudioFile(ABC):
    ext: str

    def __init__(self, media_file: str):
        if not media_file.endswith(self.ext):
            raise UnSupportedFileFormat(
                f"{media_file} does not support the {self.ext} format"
            )
        self.file = media_file

    def decode(self) -> list[str]:
        """Decode the mp3 file"""
        playable_file = [c for c in self.file.rsplit(".", 1)[0]]
        if not playable_file:
            raise UnplayableFile(f"{self.file} is unplayable")
        return playable_file

    def render(self) -> Iterator[str]:
        """Renders the file for viewing the contents"""
        return iter(self.decode())

    def reverse_render(self) -> Iterator[str]:
        """Renders the file backwards for viewing the contents"""
        return iter(reversed(self.decode()))


class MP3AudioFile(AudioFile):
    ext = ".mp3"


class WAVFile(AudioFile):
    ext = ".wav"


class OGGFile(AudioFile):
    ext = ".ogg"
