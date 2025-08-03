import os
from git import Repo

def clone_repo(repo_url, dest_dir="data/repo_files"):
    if os.path.exists(dest_dir):
        print("Repository already cloned.")
        return
    Repo.clone_from(repo_url, dest_dir)
    print(f"Cloned into {dest_dir}")

def read_code_files(root_dir):
    code_contents = []
    for subdir, _, files in os.walk(root_dir):
        for file in files:
            if file.endswith(('.py', '.js', '.ts', '.java', '.cpp', '.md')):
                with open(os.path.join(subdir, file), 'r', encoding='utf-8', errors='ignore') as f:
                    code_contents.append(f.read())
    return code_contents
