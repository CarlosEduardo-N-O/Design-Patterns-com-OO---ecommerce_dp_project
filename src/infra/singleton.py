class SingletonMeta(type):
    _instances = {}

    def __call__(cls, *args, **kwargs):
        if cls not in cls._instances:
            cls._instances[cls] = super().__call__(*args, **kwargs)
        return cls._instances[cls]


class Config(metaclass=SingletonMeta):
    def __init__(self):
        self._config = {
            'currency': 'BRL',
            'default_zipcode': '89000-000'
        }

    def get(self, key, default=None):
        return self._config.get(key, default)

    def set(self, key, value):
        self._config[key] = value


class Logger(metaclass=SingletonMeta):
    def __init__(self):
        self._records = []

    def log(self, msg: str):
        self._records.append(msg)

    def records(self):
        return list(self._records)
