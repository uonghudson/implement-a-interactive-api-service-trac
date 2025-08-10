import datetime
from typing import List, Dict

class APIService:
    def __init__(self, name: str, url: str):
        self.name = name
        self.url = url
        self.status_history: List[Dict[str, str]] = []

    def update_status(self, status: str):
        current_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.status_history.append({"time": current_time, "status": status})

    def get_status_history(self) -> List[Dict[str, str]]:
        return self.status_history


class APIServiceTracker:
    def __init__(self):
        self.services: Dict[str, APIService] = {}

    def add_service(self, name: str, url: str):
        self.services[name] = APIService(name, url)

    def remove_service(self, name: str):
        if name in self.services:
            del self.services[name]

    def update_service_status(self, name: str, status: str):
        if name in self.services:
            self.services[name].update_status(status)

    def get_service_status_history(self, name: str) -> List[Dict[str, str]]:
        if name in self.services:
            return self.services[name].get_status_history()
        else:
            return []


tracker = APIServiceTracker()

# Example usage
tracker.add_service("GitHub API", "https://api.github.com")
tracker.update_service_status("GitHub API", "UP")
tracker.update_service_status("GitHub API", "DOWN")
tracker.update_service_status("GitHub API", "UP")

print(tracker.get_service_status_history("GitHub API"))