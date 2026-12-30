import os
from dotenv import load_dotenv

load_dotenv()

Config = {
    "host": "localhost",
    "user": "qf_user",
    "password": os.getenv("db_password"),
    "database": "queryforge"
}