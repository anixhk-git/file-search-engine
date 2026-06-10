import os
import string
from collections import defaultdict

def tokenize(text):
    text = text.lower()
    text = text.translate(str.maketrans("", "", string.punctuation))
    tokens = text.split()
    return tokens

def build_index(file_paths):
    index = defaultdict(set)

    for file_path in file_paths:
        with open(file_path, "r", encoding="utf-8") as f:
            text = f.read()

        tokens = tokenize(text)

        for token in tokens:
            index[token].add(file_path)

    return index

if __name__ == "__main__":
    from crawler import find_txt_files

    folder = "sample_files"
    files = find_txt_files(folder)
    index = build_index(files)

    print(f"Index built! Total unique words: {len(index)}\n")

    # Test: pick a word you know is in your sample files
    test_word = "python"
    if test_word in index:
        print(f"'{test_word}' found in:")
        for path in index[test_word]:
            print(f"  {path}")
    else:
        print(f"'{test_word}' not found in any file.")