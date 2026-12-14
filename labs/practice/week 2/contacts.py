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