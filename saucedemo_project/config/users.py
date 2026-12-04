from config.settings import Config
from models.user import User

STANDARD_USER = User(Config.STANDARD_USERNAME, Config.SAUCE_PASSWORD)
LOCKED_USER   = User(Config.LOCKED_USERNAME,   Config.SAUCE_PASSWORD)