"""Reusable text cleaning for text files, PDFs and raw strings."""

import re
import string
from pathlib import Path


class TextCleaning:
    def __init__(self, file_name=None, text=None):
        if text is not None:
            self.text = text
        elif file_name is not None:
            path = Path(file_name)

            if path.suffix.lower() == ".pdf":
                from pypdf import PdfReader

                reader = PdfReader(path)
                self.text = "\n\n".join(
                    page.extract_text() or "" for page in reader.pages
                )
            else:
                self.text = path.read_text(encoding="utf-8")
        else:
            raise ValueError("Provide file_name or text.")

    def lowercase(self):
        self.text = self.text.lower()

    def remove_spaces(self):
        # Remove extra spaces while keeping line and paragraph breaks.
        self.text = re.sub(r"[^\S\r\n]+", " ", self.text)
        self.text = re.sub(r" *\n *", "\n", self.text)
        self.text = re.sub(r"\n{3,}", "\n\n", self.text).strip()

    def remove_special(self):
        self.text = re.sub(r"[^a-zA-Z0-9\s.]", " ", self.text)

    def remove_url(self):
        self.text = re.sub(r"https?://\S+|www\.\S+", "", self.text)

    def remove_html(self):
        self.text = re.sub(r"</?[a-zA-Z][^>]*>", "", self.text)

    def remove_duplicates(self):
        sentences = re.split(r"(?<=[.!?])\s+", self.text.strip())
        res = []

        for sentence in sentences:
            sentence = sentence.strip()
            if sentence and sentence not in res:
                res.append(sentence)

        self.text = " ".join(res)

    def remove_emoji(self):
        import emoji

        self.text = emoji.replace_emoji(self.text, "")

    def expand_contractions(self):
        import contractions

        self.text = contractions.fix(self.text)

    def spelling_correction(self):
        from textblob import TextBlob

        self.text = str(TextBlob(self.text).correct())

    def remove_punctuation(self):
        self.text = re.sub(f"[{re.escape(string.punctuation)}]", " ", self.text)

    def stemming(self):
        from nltk.stem import PorterStemmer

        stemmer = PorterStemmer()
        self.text = " ".join(stemmer.stem(word) for word in self.text.split())

    def lemmatization(self):
        import nltk
        from nltk.stem import WordNetLemmatizer

        lemmatizer = WordNetLemmatizer()

        try:
            lemmatizer.lemmatize("cars")
        except LookupError:
            nltk.download("wordnet", quiet=True, raise_on_error=True)

        self.text = " ".join(
            lemmatizer.lemmatize(word) for word in self.text.split()
        )

    def basic_cleaning(self):
        # All 10 original basic operations, in a useful order.
        # No menu, input() or confirmation.
        self.remove_html()
        self.remove_url()
        self.remove_emoji()
        self.expand_contractions()
        self.lowercase()
        self.remove_duplicates()
        self.spelling_correction()
        self.remove_punctuation()
        self.remove_special()
        self.remove_spaces()

        return self.text

    def full_cleaning(self):
        # Run all 12 individual cleaning methods automatically.
        self.basic_cleaning()
        self.lemmatization()
        self.stemming()

        return self.text

    def rag_cleaning(self):
        # Keep technical terms, decorators, punctuation and case.
        self.remove_html()
        self.remove_emoji()
        self.expand_contractions()
        self.remove_spaces()

        return self.text

    def final_response(self):
        return self.text

    def save(self, output_file):
        Path(output_file).write_text(self.text, encoding="utf-8")


def clean_text(text, mode="all"):
    """Clean raw text in a single function call and return a string."""
    obj = TextCleaning(text=text)

    if mode == "all":
        return obj.full_cleaning()
    elif mode == "rag":
        return obj.rag_cleaning()
    else:
        raise ValueError("mode must be 'all' or 'rag'.")


# Runs only when this Python file is executed directly.
# Importing exercise does not run any of this code.
if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Automatic text cleaning")
    parser.add_argument("file", nargs="?", default="Abstraction.pdf")
    parser.add_argument("--mode", choices=["all", "rag"], default="all")
    parser.add_argument("--output", default=None)
    args = parser.parse_args()

    obj = TextCleaning(file_name=args.file)

    if args.mode == "all":
        obj.full_cleaning()
    else:
        obj.rag_cleaning()

    if args.output is None:
        path = Path(args.file)
        output = path.with_name("cleaned_" + path.stem.lower() + ".txt")
    else:
        output = Path(args.output)

    obj.save(output)
    print(obj.final_response())
    print("\nCleaned text saved to:", output)
