import sys
import os

# Add the project root to the python path
project_root = os.path.dirname(os.path.abspath(__file__))
sys.path.append(project_root)

from src.main import run_demo

if __name__ == "__main__":
    run_demo()
