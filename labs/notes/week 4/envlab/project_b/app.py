"""Project B - written for greeter 2.x: hello(name, *, shout=False)."""
import greeter

print(f"[project_b] using greeter {greeter.__version__}")
print(greeter.hello("CS661", shout=True))
