"""checklib.py - tiny helper used by the CS661 lab checkers. Do not edit."""
import sys

_results = []


def check(name, fn):
    """Run one check; print PASS or FAIL with the reason."""
    try:
        fn()
    except Exception as e:  # any problem counts as a failure
        _results.append(False)
        print(f"FAIL  {name}\n        -> {type(e).__name__}: {e}")
    else:
        _results.append(True)
        print(f"PASS  {name}")


def expect_error(exc_type, fn, *args, **kwargs):
    """Fail unless fn(*args) raises exc_type."""
    try:
        fn(*args, **kwargs)
    except exc_type:
        return
    raise AssertionError(f"expected {exc_type.__name__}, but nothing was raised")


def equal(actual, expected):
    if actual != expected:
        raise AssertionError(f"expected {expected!r}, got {actual!r}")


def summary(lab):
    passed = sum(_results)
    print(f"\n{lab}: {passed}/{len(_results)} checks passed")
    if passed == len(_results):
        print("All done - show your instructor or move on to the next part.")
    return 0 if passed == len(_results) else 1


def load(module_name, *names):
    """Import names from the student's module, or stop with a clear message."""
    try:
        mod = __import__(module_name, fromlist=list(names))
        return [getattr(mod, n) for n in names]
    except Exception as e:
        print(f"FAIL  could not import {', '.join(names)} from {module_name}\n        -> {type(e).__name__}: {e}")
        print("Run this checker from the folder that contains your code.")
        sys.exit(1)
