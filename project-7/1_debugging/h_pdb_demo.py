"""
Part 1 - Example H: stepping through code with the pdb debugger.

The function below should count how many words in a sentence are
longer than `min_len` characters, but it reports one too few.

Uncomment the breakpoint() line and run:   python h_pdb_demo.py
At the (Pdb) prompt, try these commands:

    l          list the source code around the current line
    n          run the Next line (step over function calls)
    s          Step into a function call
    p word     Print the value of an expression (here: word)
    p count    ...or count
    pp locals()   pretty-print every local variable
    w          Where am I? (show the call stack)
    c          Continue running until the next breakpoint / the end
    q          Quit the debugger (stops the program)

Tip: you can also start any script under the debugger without editing it:
    python -m pdb h_pdb_demo.py
"""


def count_long_words(sentence, min_len):
    count = 0
    for word in sentence.split():
        # breakpoint()            # <-- uncomment me, then step with n / p word / p count
        if len(word) > min_len + 1:      # BUG: should be  len(word) > min_len
            count += 1
    return count

text = "Python makes testing really simple"
print("Words longer than 5 letters:", count_long_words(text, 5))
# Expected 4 (Python, testing, really, simple) -- but it prints 1. Use pdb to see why.
