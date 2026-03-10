import sys
import pathlib
import re

class Poem:
    def __init__(self, input_text: str = None, file_path: pathlib.Path = None):
        """Initializes the Poem.

        Args:
            input_text (str, optional): the raw text of the poem. Defaults to None.
            file_path (pathlib.Path, optional): the path to the file containing the poem. Defaults to None.
        """
        self.text = input_text
        self.file_path = file_path
        self.lines = []
        if self.file_path: self.load_text()


    def load_text(self):
        """Loads the text from the informed file path.
        """
        if self.file_path is not None:
            with open(self.file_path, 'r') as file:
                self.text = file.read()
    

    def digest(self):
        """Processes the poem.
        """
        self.split_lines()
        self.digest_lines()
    

    def split_lines(self):
        """Splits the poem in lines.
        """
        self.lines = self.text.splitlines()
        self.lines = [PoemLine(line) for line in self.lines if line != '']
    

    def digest_lines(self):
        """Processes each poem line.
        """
        for line in self.lines: line.digest()


class PoemLine:
    def __init__(self, raw_text: str):
        """Initializes the poem line.

        Args:
            raw_text (str): the raw text of the line.
        """
        self.raw_text = raw_text
        self.words = None


    def digest(self):
        """Processes the poem line.
        """
        self.split_words()
        self.digest_words()


    def split_words(self):
        """Splits the poem line in words.
        """
        self.words = self.raw_text.split()
        self.words = [Word(word) for word in self.words]
    

    def digest_words(self):
        """Processes each poem word.
        """
        for word in self.words: word.digest()
    

    def __str__(self):
        return self.raw_text


class Word:
    def __init__(self, raw_word: str):
        """Initializes the poem word.

        Args:
            raw_word (str): the raw text of the word.
        """
        self.raw_word = raw_word
        self.cleaned_word = None
        self.bad_chars = [
            '!', '"', '#', '$', '%', '&', "'", '(', ')', '*', '+', ',', '.', '/', ':', ';', '<', '=', '>', '?', '@', '[', '\\', ']', '^', '_', '`', '{', '|', '}', '~'
        ]
        pass


    def digest(self):
        """Processes the word.
        """
        self.remove_punctuation()
    

    def remove_punctuation(self):
        """Removes punctuation from the word.
        """
        for bad_char in self.bad_chars:
            self.raw_word = self.raw_word.replace(bad_char, '')


    def __str__(self):
        if self.cleaned_word:
            return self.cleaned_word
        return self.raw_word


if __name__ == '__main__':
    input_poem = sys.argv[1]

    if pathlib.Path(input_poem).is_file():
        poem = Poem(file_path=input_poem)
    else:
        poem = Poem(input_text=input_poem)
    
    poem.digest()