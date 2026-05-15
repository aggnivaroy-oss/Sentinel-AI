import re

class TextAnalyzer:

    def clean_text(self, text):

        # lowercase

        text = text.lower()

        # remove urls

        text = re.sub(r"http\S+", "", text)

        # remove numbers

        text = re.sub(r"\d+", "", text)

        # remove punctuation

        text = re.sub(r"[^a-zA-Z\s]", "", text)

        # remove extra spaces

        text = re.sub(r"\s+", " ", text).strip()

        return text


analyzer = TextAnalyzer()