"""greeter 2.0 - same library, NEW API (breaking change from 1.0)."""
__version__ = "2.0"


def hello(name, *, shout=False):
    """Version 2 API: name is now REQUIRED; optional keyword-only shout."""
    text = f"Hello, {name}, from greeter {__version__}!"
    return text.upper() if shout else text


def main():
    print(hello("command line", shout=True))
