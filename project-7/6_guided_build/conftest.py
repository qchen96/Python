# Keep the deliberately-buggy debug_challenge out of a plain `pytest` run here.
# To do the challenge:   cd debug_challenge   then   python -m pytest -v
collect_ignore = ["debug_challenge"]
