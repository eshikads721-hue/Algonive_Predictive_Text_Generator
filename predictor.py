import os


class PredictiveTextGenerator:

    def __init__(self, filename):
        self.filename = filename
        self.model = {}

        # Create the training file if it doesn't exist
        if not os.path.exists(self.filename):
            open(self.filename, "w").close()

        self.train_model()

    # -------------------------------
    # Train the model
    # -------------------------------
    def train_model(self):
        self.model = {}

        with open(self.filename, "r", encoding="utf-8") as file:

            for line in file:

                words = line.strip().lower().split()

                for i in range(len(words) - 1):

                    current_word = words[i]
                    next_word = words[i + 1]

                    if current_word not in self.model:
                        self.model[current_word] = {}

                    if next_word not in self.model[current_word]:
                        self.model[current_word][next_word] = 0

                    self.model[current_word][next_word] += 1

    # -------------------------------
    # Predict next words
    # -------------------------------
    def predict_next_word(self, sentence):

        words = sentence.lower().split()

        if len(words) == 0:
            return []

        last_word = words[-1]

        if last_word not in self.model:
            return []

        predictions = self.model[last_word]

        sorted_predictions = sorted(
            predictions.items(),
            key=lambda x: x[1],
            reverse=True
        )

        return [word for word, count in sorted_predictions[:5]]

    # -------------------------------
    # Add a new sentence
    # -------------------------------
    def add_sentence(self, sentence):

        sentence = sentence.strip()

        if sentence == "":
            return

        with open(self.filename, "a", encoding="utf-8") as file:
            file.write(sentence + "\n")

        # Retrain the model
        self.train_model()