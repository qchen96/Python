"""Lab 1.1: text (str) versus bytes, and the UTF-8 encoding."""
text = "Hello, café"
data = text.encode("utf-8")          # text  -> bytes  (what a socket can send)

print("text :", text, "| type:", type(text).__name__, "| length:", len(text))
print("bytes:", data, "| type:", type(data).__name__, "| length:", len(data))
print("back to text:", data.decode("utf-8"))   # bytes -> text
