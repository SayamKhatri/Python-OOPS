from datetime import datetime
from enum import Enum 

class Level(Enum):
    DEBUG = 10
    INFO = 20
    WARNING = 30
    ERROR = 40 
    FATAL = 50

class LogRecord:
    def __init__(self, logger_name, level, msg, metadata = None):
        self.timestamp = datetime.now()
        self.logger_name = logger_name
        self.level = level 
        self.msg = msg 
        self.metadata = metadata

class LogFormatter:
    def __init__(self, fmt="{ascii_time} | {level} | {name} | {msg} | {meta}"):
        self.fmt = fmt 

    def format(self, record: LogRecord):
        asctime = record.timestamp.strftime("%d/%m/%Y, %H:%M:%S")
        level = record.level
        name = record.logger_name
        msg = record.msg 
        meta = record.metadata

        return self.fmt.format(ascii_time=asctime, level = level, name=name, msg=msg, meta=meta)
    
