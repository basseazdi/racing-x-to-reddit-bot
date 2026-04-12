import json
import os
from threading import Lock


class StateStore:
    def __init__(self, path: str):
        self.path = path
        self.lock = Lock()
        os.makedirs(os.path.dirname(path), exist_ok=True)
        if not os.path.exists(path):
            self._write({
                "posted_news_urls": [],
                "match_threads": {},
                "posted_match_events": []
            })

    def _read(self):
        with open(self.path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _write(self, data):
        with open(self.path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

    def has_news_url(self, url: str) -> bool:
        with self.lock:
            data = self._read()
            return url in data["posted_news_urls"]

    def add_news_url(self, url: str):
        with self.lock:
            data = self._read()
            if url not in data["posted_news_urls"]:
                data["posted_news_urls"].append(url)
            self._write(data)

    def has_match_event(self, key: str) -> bool:
        with self.lock:
            data = self._read()
            return key in data["posted_match_events"]

    def add_match_event(self, key: str):
        with self.lock:
            data = self._read()
            if key not in data["posted_match_events"]:
                data["posted_match_events"].append(key)
            self._write(data)