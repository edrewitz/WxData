import subprocess as _subprocess
import time as _time

def commit_and_push(folder_path, 
                    commit_message, 
                    retries=3):
    
    """
    This function commits and pushes the contents of a folder to GitHub
    
    Required Arguments:
    
    1) folder_path (String) - Path of the directory.
    
    2) commit_message (String) - Detailed message for the commit. 
    
    Optional Arguments: 
    
    1) retries (Integer) - Number of retries. 
   
    """
    _subprocess.run(["git", "add", folder_path], check=True)

    # Check if there are staged changes
    status = _subprocess.run(["git", "diff", "--staged", "--quiet"])
    if status.returncode == 0:
        return

    _subprocess.run(["git", "commit", "-m", commit_message], check=True)

    for attempt in range(retries):
        # Sync with any commits pushed while plots were generating
        _subprocess.run(["git", "pull", "--rebase", "origin", "main"], check=True)
        push = _subprocess.run(["git", "push", "origin", "main"])
        if push.returncode == 0:
            print(f"Pushed: {commit_message}")
            return
        _time.sleep(2)

    raise RuntimeError(f"Failed to push {commit_message} after {retries} attempts.")