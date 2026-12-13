from datetime import datetime
import requests


def generate_log(log_data=None):
    """Writes a list of log entries to a timestamped .txt file."""
    if log_data is None:
        log_data = ["User logged in", "User updated profile", "Report exported"]

    if not isinstance(log_data, list):
        raise ValueError("log_data must be a list.")

    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"

    with open(filename, "w", encoding="utf-8") as file:
        for entry in log_data:
            file.write(f"{entry}\n")

    print(f"Log written to {filename}")
    return filename


def fetch_data():
    """Fetches sample post data from a public API."""
    response = requests.get("https://typicode.com")
    if response.status_code == 200:
        return response.json()
    return {}


if __name__ == "__main__":
    sample_logs = ["User logged in", "User updated profile", "Report exported"]
    generate_log(sample_logs)

    post = fetch_data()
    print("Fetched Post Title:", post.get("title", "No title found"))
