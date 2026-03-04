import os
import subprocess
from datetime import datetime

# Configuration: Add your local repo paths here
DIRECTORIES = [
    r"/Users/paraspingale/Desktop/lb",
    r"/Users/paraspingale/Desktop/python"
]

def sync_to_github():
    for repo_path in DIRECTORIES:
        if not os.path.exists(repo_path):
            print(f"Path not found: {repo_path}")
            continue

        try:
            os.chdir(repo_path)
            # 1. Stage changes
            subprocess.run(["git", "add", "."], check=True)
            
            # 2. Commit with a timestamp
            commit_msg = f"Auto-update: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
            subprocess.run(["git", "commit", "-m", commit_msg], check=True)
            
            # 3. Push to GitHub
            subprocess.run(["git", "push" , "origin" , "main"], check=True)
            
            print(f"Successfully updated: {repo_path}")
        except subprocess.CalledProcessError:
            print(f"No changes to commit or error in: {repo_path}")
            
            
            
            
            
            

if __name__ == "__main__":
    sync_to_github()