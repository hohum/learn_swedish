"""Day 2. Serve models/sklearn with MLServer on your own computer. Stop it with Ctrl+C.

On the cluster, the MLServer runtime does this for you. Here you see what it does inside its container.
"""
import os
import signal
import sys
from pathlib import Path

os.environ.setdefault("MLSERVER_HOST", "127.0.0.1")  # only this computer can reach it
os.environ.setdefault("MLSERVER_PARALLEL_WORKERS", "0")  # one process is enough here
if sys.platform == "win32":  # MLServer is made for Linux and wants signals that Windows lacks
    signal.SIGQUIT = signal.SIGTERM
    from mlserver.server import MLServer
    MLServer._add_signal_handlers = lambda self: None

from mlserver.cli.main import main

if __name__ == "__main__":
    sys.argv = ["mlserver", "start", str(Path(__file__).resolve().parent / "models" / "sklearn")]
    main()
