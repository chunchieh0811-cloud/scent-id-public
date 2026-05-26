import json
import time
import os

TRACE_PATH = "D:\\Scent-ID\\kernel_trace.log"

class TraceEngine:
    def __init__(self):
        self.enabled = True

    def log(self, action, payload, version):
        if not self.enabled:
            return

        entry = {
            "ts": time.time(),
            "version": version,
            "action": action,
            "payload": payload
        }

        with open(TRACE_PATH, "a", encoding="utf-8") as f:
            f.write(json.dumps(entry) + "\n")


class TraceReplayEngine:
    def load_trace(self):
        if not os.path.exists(TRACE_PATH):
            return []

        events = []
        with open(TRACE_PATH, "r", encoding="utf-8") as f:
            for line in f:
                try:
                    events.append(json.loads(line))
                except:
                    pass
        return events

    def replay(self):
        events = self.load_trace()
        print("=== P7.7 TRACE REPLAY START ===")
        for e in events:
            print(f"[v{e['version']}] {e['action']} -> {e['payload']}")
        print("=== REPLAY END ===")
        return events
