from log_record import Level, LogFormatter, LogRecord
from handler import Handler, FileHandler, ConsoleHandler

class Logger:
    def __init__(self, name, level= Level.DEBUG):
        self.name = name
        self.level = level
        self.handlers = []

    def add_handler(self, handler: Handler):
        self.handlers.append(handler)

    def log(self, level: Level, msg: str, metadata= None):
        if self.level.value > level.value:
            return 
        
        record = LogRecord(self.name, level=level, msg=msg, metadata=metadata)

        for hander in self.handlers: 
            hander.handle(record)

    def info(self, msg, metadata=None):
        return self.log(Level.INFO, msg=msg, metadata=metadata)
    
    def debug(self, msg, metadata=None):
        return self.log(Level.DEBUG, msg=msg, metadata=metadata)
    
    def error(self, msg, metadata=None):
        return self.log(Level.ERROR, msg=msg, metadata=metadata)
    

# Demo 
logger = Logger('ML-Service')
logger.add_handler(ConsoleHandler())
logger.add_handler(FileHandler())

logger.info("Model loaded")
logger.error("Prediction failed", {"id": 123})