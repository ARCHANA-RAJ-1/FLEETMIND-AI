import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parents[2]
load_dotenv(BASE_DIR / ".env")


def get_database_config_status():

    mysql_configured = all([
        os.getenv("MYSQL_HOST"),
        os.getenv("MYSQL_USER"),
        os.getenv("MYSQL_PASSWORD"),
        os.getenv("MYSQL_DATABASE")
    ])

    mongodb_configured = bool(os.getenv("MONGO_URI"))

    return {
        "mysql": {
            "configured": mysql_configured,
            "database": os.getenv("MYSQL_DATABASE")
        },
        "mongodb": {
            "configured": mongodb_configured,
            "database": os.getenv("MONGO_DATABASE")
        }
    }