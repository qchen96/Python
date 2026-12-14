"""greeter 1.0 - a tiny library used by the EnvLab guided project."""
__version__ = "1.0"


def hello():
    """Version 1 API: no arguments."""
    return f"Hello from greeter {__version__}!"


def main():
    """Entry point for the 'greet' command that pip installs into the venv's bin folder."""
    print(hello())
