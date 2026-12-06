import re
from collections import Counter

def count_specific_word(text, search_word):
    """Count occurrences of search_word in text. Returns 0 if no matches."""
    if not text or not search_word:
        return 0
    # Get clean words, lowercase so "The" and "the" count as same word
    words = re.findall(r"\b\w+\b", text.lower())
    search = search_word.lower().strip()
    count = 0
    for word in words:
        if word == search:
            count += 1
        else:
            # Not a match, keep counting
            pass
    return count

def identify_most_common_word(text):
    """Return the most common word. Returns None if empty."""
    if not text or not text.strip():
        return None
    words = re.findall(r"\b\w+\b", text.lower())
    if not words:
        return None
    else:
        counter = Counter(words)
        most_common = counter.most_common(1)[0][0]
        return most_common

def calculate_average_word_length(text):
    """Return average word length as float. Punctuation excluded. 0 if empty."""
    if not text or not text.strip():
        return 0
    words = re.findall(r"\b\w+\b", text)
    if not words:
        return 0
    else:
        total_length = 0
        for word in words:
            total_length += len(word)
        return total_length / len(words)

def count_paragraphs(text):
    """Count paragraphs based on empty lines. Returns 1 if empty."""
    if text == "":
        return 1
    # Split on one or more blank lines
    parts = re.split(r"\n\s*\n", text.strip())
    paragraphs = []
    for part in parts:
        if part.strip():
            paragraphs.append(part)
        else:
            pass
    if len(paragraphs) == 0:
        return 1
    else:
        return len(paragraphs)

def count_sentences(text):
    """Count sentences based on . ! ? Returns 1 if empty."""
    if text == "":
        return 1
    # Each group of . ! ? counts as one sentence ending
    endings = re.findall(r"[.!?]+", text)
    if len(endings) == 0:
        return 0
    else:
        return len(endings)

def main():
    # Try to read the article file if it exists
    article_text = ""
    file_found = False
    for filename in ["news_article.txt", "article.txt", "News_Article.txt"]:
        try:
            with open(filename, "r", encoding="utf-8") as f:
                article_text = f.read()
            file_found = True
            break
        except FileNotFoundError:
            continue

    if not file_found:
        print("Article file not found. Paste / use the article text below.")
        print("Using empty text for now - place your article in news_article.txt")
    else:
        print("Article loaded successfully.")
        print(f"Paragraphs: {count_paragraphs(article_text)}")
        print(f"Sentences: {count_sentences(article_text)}")
        print(f"Most common word: {identify_most_common_word(article_text)}")
        print(f"Average word length: {calculate_average_word_length(article_text):.2f}")

    # While loop: keep asking for a word until user types 'quit'
    while True:
        word = input("\nEnter a word to count (or type 'quit' to exit): ").strip()
        if word.lower() == "quit":
            print("Goodbye!")
            break
        else:
            count = count_specific_word(article_text, word)
            print(f"'{word}' appears {count} time(s).")

if __name__ == "__main__":
    main()