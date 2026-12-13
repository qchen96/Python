# Keep the deliberately-broken bug_hunt tests out of a plain `pytest` run
# in this folder. To work on the bug hunt:   cd bug_hunt   then   pytest -v
collect_ignore = ["bug_hunt"]
