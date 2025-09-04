

class Config():
    DEBUG = False
    SQL_ALCHEMY_TRACK_MODIFICATIONS = False


class LocalDevelopmentConfig(Config):
    SQLALCHEMY_DATABASE_URI = "sqlite:///database.sqlite3"
    DEBUG = True
    SECURITY_PASSWORD_HASH = "bcrypt"
    SECURITY_PASSWORD_SALT = "somerandomsalt"
    SECRET_KEY = "mysecretkey"
    SECURITY_TOKEN_AUTHENTICATION_HEADER = "Authentication"

    CACHE_TYPE = "RedisCache"
    CASHE_DEFAULT_TIMEOUT = 30
    CASHE_REDIS_POST = 6379

    WTF_CSRF_ENABLED = False

