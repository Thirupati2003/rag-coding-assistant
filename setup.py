import os
import dotenv
from pathlib import Path

dotenv.load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
if not GOOGLE_API_KEY:
    raise ValueError("GOOGLE_API_KEY environment variable is not set.")
else:
    print("Google API Key is set.")

PROJECT_DIR = Path("/home/aatif/Desktop/RAG/work/project")
SUPPORTED_EXTENSIONS = [".jsx",".js",".html",".css",".json",".md"]
EXCLUDED_DIRS = ["node_modules"]
EXCLUDED_FILES = ["package-lock.json"]

def list_project_files(project_dir):
    project_path = Path(project_dir)
    if not project_path.exists():
        raise FileNotFoundError(f"The directory {project_dir} does not exist.")
    
    files = []
    for ext in SUPPORTED_EXTENSIONS:
        files.extend(project_path.rglob(f"*{ext}"))
    
    # Exclude specified directories and files
    files = [f for f in files if not any(excluded in str(f) for excluded in EXCLUDED_DIRS)]
    files = [f for f in files if f.name not in EXCLUDED_FILES]
    
    return files



