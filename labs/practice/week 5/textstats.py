# Create textstats.py with word_count(text), longest_word(text),
# word_frequencies(text, *, ignore_case=True)

def word_count(text):
    return len(text.split())

def longest_word(text):
    words = text.split()
    return max(words, key=len) if words else ""

def word_frequencies(text, *, ignore_case=True):
    words = text.split()
    if ignore_case:
        words = [word.lower() for word in words]
    frequency = {}
    for word in words:
        frequency[word] = frequency.get(word, 0) + 1
    return frequency