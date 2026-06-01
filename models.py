import random
import json
import os


class GuessTheNumberGame:
    SAVE_FILE = "highscore.json"

    def __init__(self):
        self.secret_number = 0
        self.attempts = 0
        self.max_number = 10
        self.difficulty = "Easy"
        self.high_score = self.load_high_score()

    def choose_difficulty(self, difficulty):
        self.difficulty = difficulty

        if difficulty == "Easy":
            self.max_number = 10
        elif difficulty == "Medium":
            self.max_number = 50
        elif difficulty == "Hard":
            self.max_number = 100
        else:
            self.max_number = 10

        self.secret_number = random.randint(1, self.max_number)
        self.attempts = 0

    def check_guess(self, guess):
        self.attempts += 1

        if self.difficulty == "Easy":
            threshold = 2
        elif self.difficulty == "Medium":
            threshold = 5
        else:  # Hard
            threshold = 10

        diff = guess - self.secret_number

        if diff == 0:
            self.update_high_score()
            return "Correct!"

        if diff < 0:
            if abs(diff) <= threshold:
                return "low"
            return "Too low!"
        else:
            if diff <= threshold:
                return "high"
            return "Too high!"

    def update_high_score(self):
        if self.high_score == 0 or self.attempts < self.high_score:
            self.high_score = self.attempts
            with open(self.SAVE_FILE, "w") as file:
                json.dump({"high_score": self.high_score}, file)

    def load_high_score(self):
        if os.path.exists(self.SAVE_FILE):
            try:
                with open(self.SAVE_FILE, "r") as file:
                    data = json.load(file)
                    return data.get("high_score", 0)
            except (json.JSONDecodeError, IOError):
                return 0
        return 0