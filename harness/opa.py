"""Version/hash-pinned real OPA process; only this owned process is stopped."""

import hashlib
import json
import os
import socket
import subprocess
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any


class Opa:
    def __init__(self, root: Path) -> None:
        self.root = root
        self.process: subprocess.Popen[bytes] | None = None
        self.url = ""
        self.policy_sha256 = hashlib.sha256((root / "harness/policy.rego").read_bytes()).hexdigest()

    def __enter__(self) -> "Opa":
        pin = json.loads((self.root / "data/opa_binary.json").read_text(encoding="utf-8"))
        binary = self.root / pin["path"]
        if hashlib.sha256(binary.read_bytes()).hexdigest() != pin["sha256"]:
            raise ValueError("OPA binary differs from official release pin")
        with socket.socket() as sock:
            sock.bind(("127.0.0.1", 0))
            port = sock.getsockname()[1]
        self.url = f"http://127.0.0.1:{port}"
        self.process = subprocess.Popen([str(binary), "run", "--server", "--addr", f"127.0.0.1:{port}",
            "--disable-telemetry", "--log-level=error", str(self.root / "harness/policy.rego")],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
            creationflags=subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0)
        deadline = time.monotonic() + 10
        while time.monotonic() < deadline:
            if self.process.poll() is not None:
                self.__exit__(None, None, None)
                raise RuntimeError("OPA failed to start; check policy with opa check")
            try:
                with urllib.request.urlopen(self.url + "/health", timeout=0.2):
                    return self
            except (urllib.error.URLError, TimeoutError):
                time.sleep(0.02)
        self.__exit__(None, None, None)
        raise TimeoutError("OPA health deadline")

    def evaluate(self, value: dict[str, Any], expected_policy_sha256: str) -> dict[str, Any]:
        if expected_policy_sha256 != self.policy_sha256:
            raise ValueError("snapshot selects a different OPA policy")
        request = urllib.request.Request(self.url + "/v1/data/wga/result",
            data=json.dumps({"input": value}).encode(), headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(request, timeout=5) as response:
            result: dict[str, Any] = json.load(response)["result"]
        return result

    def __exit__(self, *args: object) -> None:
        if self.process is not None:
            self.process.terminate()
            self.process.wait(timeout=5)
            self.process = None
