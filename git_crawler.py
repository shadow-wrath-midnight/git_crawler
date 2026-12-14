import requests
import subprocess

# username = "USERNAME"
username = "dmalan"

url = f"https://api.github.com/users/{username}/repos"

response = requests.get(url, params={
    "per_page": 100,
    "type": "owner"
})

repos = response.json()

for repo in repos:
    repo_name = repo["name"]
    clone_url = repo["clone_url"]

    print(f"Cloning {repo_name}...")

    subprocess.run(["git", "clone", clone_url])

print("Finished downloading repositories!")