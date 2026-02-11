import os
from dotenv import load_dotenv

load_dotenv(".env")

MAX_BOT = int(os.getenv("MAX_BOT", "200"))

DEVS = list(map(int, os.getenv("DEVS", "7057502492").split()))

API_ID = int(os.getenv("API_ID", "22410897"))

API_HASH = os.getenv("API_HASH", "a746b342a0fab522229835892ead0942")

BOT_TOKEN = os.getenv("BOT_TOKEN", "8071451055:AAGEhOgfjv343wpVcE3sRpMM-ZW1CFU0OSE")

OWNER_ID = int(os.getenv("OWNER_ID", "7057502492"))

BLACKLIST_CHAT = list(map(int, os.getenv("BLACKLIST_CHAT", "-1003772110890").split()))

RMBG_API = os.getenv("RMBG_API", "a6qxsmMJ3CsNo7HyxuKGsP1o")

MONGO_URL = os.getenv("MONGO_URL", "mongodb+srv://Apalakapalak:Apalakapalak@apalakapalak.84vdobg.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0")

LOGS_MAKER_UBOT = int(os.getenv("LOGS_MAKER_UBOT", "-1003772110890"))
