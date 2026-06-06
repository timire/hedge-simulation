"""Entry point — launches the Streamlit dashboard."""
from dotenv import load_dotenv
load_dotenv()

from dashboard.main import run

if __name__ == "__main__":
    run()
