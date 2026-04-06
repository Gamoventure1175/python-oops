from sys import exit
from file_formats import (
    AudioFile,
    MP3AudioFile,
    OGGFile,
    UnSupportedFileFormat,
    WAVFile,
)
from media_player import MediaPlayer


class MediaPlayerApp:
    def __init__(self):
        self._MediaPlayer = MediaPlayer()
        self._supportedFiles = {
            "mp3": MP3AudioFile,
            "ogg": OGGFile,
            "wav": WAVFile,
        }
        self._file: None | AudioFile = None

        self._choices = {
            "1": self._load,
            "2": self.play_file,
            "3": self.reverse_play,
            "4": self.quit,
        }

    def show_choices(self):
        print(
            """
1: Load file
2: Play file
3: Reverse file
4: Quit            
            """
        )

    def run(self):
        while True:
            self.show_choices()
            choice = input("Enter your choice: ")
            action = self._choices.get(choice)
            if not action:
                print("This choice does not exist")
            action()

    def _load(self):
        try:
            file = input("Enter a file name: ")
            file_ext = file.rsplit(".", 1)[-1]
            supported_format = self._supportedFiles.get(file_ext)
            if not supported_format:
                print(f"{file} not supported")
                return

            self._file = supported_format(file)
        except UnSupportedFileFormat as e:
            print(e)

    def play_file(self):
        try:
            if not self._file:
                print("File not loaded yet")
                return

            print("Playing the file")
            playable_file = self._file.render()
            while True:
                print(self._MediaPlayer.play(playable_file))

        except StopIteration:
            print("Finished playing the file")

    def reverse_play(self) -> None:
        try:
            if not self._file:
                print("File not loaded yet")
                return

            print("Playing the file in reverse")
            playable_file = self._file.reverse_render()
            while True:
                print(self._MediaPlayer.play(playable_file))

        except StopIteration:
            print("Finished playing the file in reverse")

    def quit(self) -> None:
        print("Thank you for using the media player app")
        exit(0)


if __name__ == "__main__":
    MediaPlayerApp().run()
