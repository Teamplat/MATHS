# Study-video engine

Renders narrated, animated IB Maths AA HL study videos from a Python spec (`specs/<id>.py`).
See `GUIDE.md` (how to write a spec) and `PROMPT.md` (the brief every video follows).

Setup: `pip install kokoro-onnx soundfile matplotlib sympy scipy opencv-python-headless pycairo`, then put
`kokoro-v1.0.onnx` and `voices-v1.0.bin` (kokoro-onnx GitHub release `model-files-v1.0`) in `models/`.

Build: `python3 -m engine.build specs/2.5.py` (`--check`, `--contact`, `--only q3` for previews).
