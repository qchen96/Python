#%%
# Guided Hands-on build: Word frequency counter -- contact book
# use two tools -- dictionaries and comprehensions;functions, *args/**kwargs
# turning code into a resusable module


# Stage 1: Word frequency counter, basic version
# 1. Create week2_wordcount.py
# 2. Start from a block of text and split it into words:

text = "the quick brown fox jumps over the lazy dog the fox runs"
words = text.split() # list of strings, each string is a word in the string text
print(words) #['the','quick','brown','fox','jumps','over','the','lazy','dog','the','fox','runs']
#%%

# 3. Build a frequency dictionary by hand , incrementing a counter for each word:

counts = {} # empty dictionary
for word in words: # word in words as key:
    if word in counts:
        counts[word] +=1 # count frequency of the same word as value in the dictionary
    else:
        counts[word] = 1 # word only appear once
print(counts) # a dictionary with word as key and frequency as value

#%%

# a short cut for above code
counts_shortcut = {}
for word in words: # dict[key] = value
    # dict.get(key) = value
    counts_shortcut[word] = counts_shortcut.get(word, 0) + 1
print(f"Shortcut to count:", counts_shortcut)

# %%
# Stage 2: Comprehensions and Sorting 
# add filtering and ranking 

# ship short, unimportant words

long_words = [w for w in words if len(w) > 3]

# a dict comprehension version of the same counting idea,
# built from a set of unique words

counts2 = {w: words.count(w) for w in set(words)}

# rank by frequence, highest first

ranked = sorted(counts2.items(),key = lambda item: item[1], reverse = True)
print("\nTop three frequent words: \n")
for word, n in ranked[:3]:
    print(f"{word}:{n}")

    #%% Stage 3: Refactor into a Function

def word_frequency(text, min_length = 1):
    words = [w for w in text.split() if len(w) >= min_length]
    counts = {}
    for w in words:
        counts[w] = counts.get(w,0) +1
    return counts
print(word_frequency(text))
print(word_frequency(text,min_length = 4))

#%% Stage 4: Contact Book as Its Own Module
# contacts.py

def add_contact(book, name, **fields):
    book[name] = fields
    return book

def find_contact(book,name):
    return book.get(name,"Not found")

def list_contacts(book):
    return [f"{name}: {info}" for name, info in book.items()]
# 

#%% use tabulate model for a pretty-list

import tabulate as tb
rows = [(name,info) for name,info in book.items()]
print(tb.tabulate(
    rows,
    headers = ["Name","Information"],
    tablefmt = "fancy_grid"
))