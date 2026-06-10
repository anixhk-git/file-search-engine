import math
from collections import Counter

def compute_tf(tokens):
    tf = {}
    token_counts = Counter(tokens)
    total_tokens = len(tokens)
    for word, count in token_counts.items():
        tf[word] = count / total_tokens
    return tf

def compute_idf(all_tokens_per_file):
    idf = {}
    total_files = len(all_tokens_per_file)
    all_words = set(word for tokens in all_tokens_per_file.values() for word in tokens)
    for word in all_words:
        files_with_word = sum(1 for tokens in all_tokens_per_file.values() if word in tokens)
        idf[word] = math.log(total_files / files_with_word)
    return idf

def compute_tfidf(file_paths, tokenize_func):
    all_tokens_per_file = {}
    for file_path in file_paths:
        with open(file_path, "r", encoding="utf-8") as f:
            text = f.read()
        all_tokens_per_file[file_path] = tokenize_func(text)

    idf = compute_idf(all_tokens_per_file)

    tfidf_scores = {}
    for file_path, tokens in all_tokens_per_file.items():
        tf = compute_tf(tokens)
        tfidf_scores[file_path] = {}
        for word in tf:
            tfidf_scores[file_path][word] = tf[word] * idf.get(word, 0)

    return tfidf_scores

if __name__ == "__main__":
    from crawler import find_txt_files
    from indexer import tokenize

    folder = "sample_files"
    files = find_txt_files(folder)
    tfidf_scores = compute_tfidf(files, tokenize)

    test_word = "python"
    print(f"TF-IDF scores for '{test_word}':\n")

    results = []
    for file_path, scores in tfidf_scores.items():
        score = scores.get(test_word, 0)
        results.append((file_path, score))

    results.sort(key=lambda x: x[1], reverse=True)

    for file_path, score in results:
        print(f"  {file_path} → score: {score:.4f}")