class FermiPicoBagel:
    def __init__(self, length=3):
        self.length = length
        self.secret = self._generate_secret()
        self.history = []  # ✅ store (guess, result) pairs

    def _generate_secret(self):
        import random
        digits = list("0123456789")
        random.shuffle(digits)
        return "".join(digits[:self.length])

    def check_guess(self, guess: str):
        if len(guess) != self.length or not guess.isdigit():
            result = "Invalid guess"
        elif guess == self.secret:
            result = "You won! 🎉"
        else:
            result = self._get_hint(guess)

        # ✅ Save guess + result to history
        self.history.append((guess, result))
        return result

    def _get_hint(self, guess: str):
        hints = []
        for i in range(self.length):
            if guess[i] == self.secret[i]:
                hints.append("Fermi")
            elif guess[i] in self.secret:
                hints.append("Pico")
        if not hints:
            return "Bagel"
        return " ".join(hints)

    def get_history(self):
        return self.history
