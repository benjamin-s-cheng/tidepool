import os
import subprocess
import sys
import time
from urllib.request import urlopen

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SERVICES = [
    ("tidepool.services.collector", "8301"),
    ("tidepool.services.ranker", "8302"),
    ("tidepool.services.summarizer", "8303"),
    ("tidepool.services.chat", "8304"),
    ("tidepool.services.gateway", "8300"),
]


def wait_health(port):
    deadline = time.time() + 15
    url = "http://127.0.0.1:%s/health" % port
    while time.time() < deadline:
        try:
            with urlopen(url, timeout=1) as res:
                if res.status == 200:
                    return
        except Exception:
            time.sleep(0.15)
    raise RuntimeError(url)


def main():
    procs = []
    try:
        for module, port in SERVICES:
            env = dict(os.environ)
            env["PORT"] = port
            procs.append(subprocess.Popen([sys.executable, "-m", module], cwd=ROOT, env=env))
        for _module, port in SERVICES:
            wait_health(port)
        print("gateway http://127.0.0.1:8300")
        while True:
            time.sleep(0.5)
    except KeyboardInterrupt:
        pass
    finally:
        for proc in procs:
            if proc.poll() is None:
                proc.terminate()


if __name__ == "__main__":
    main()
