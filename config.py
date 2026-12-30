import os
from dotenv import load_dotenv

load_dotenv()

BASE_UI_URL: str = os.getenv("BASE_UI_URL", "https://ru.yougile.com/team/")
BASE_API_URL: str = os.getenv("BASE_API_URL", "https://yougile.com/api-v2/projects")    # noqa: E501

YOUGILE_TOKEN: str = os.getenv("YOUGILE_TOKEN", "")
YOUGILE_LOGIN: str = os.getenv("YOUGILE_LOGIN", "")
YOUGILE_PASSWORD: str = os.getenv("YOUGILE_PASSWORD", "")
