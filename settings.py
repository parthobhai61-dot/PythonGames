"""
Settings - গেমের global settings (sound, difficulty ইত্যাদি) হ্যান্ডেল করে
"""


class Settings:
    def __init__(self):
        self.sound_on = True
        self.music_volume = 0.5
        self.difficulty = "Normal"  # Easy / Normal / Hard
        self.difficulties = ["Easy", "Normal", "Hard"]

    def toggle_sound(self):
        self.sound_on = not self.sound_on

    def cycle_difficulty(self):
        idx = self.difficulties.index(self.difficulty)
        idx = (idx + 1) % len(self.difficulties)
        self.difficulty = self.difficulties[idx]

    def volume_up(self):
        self.music_volume = min(1.0, round(self.music_volume + 0.1, 1))

    def volume_down(self):
        self.music_volume = max(0.0, round(self.music_volume - 0.1, 1))
