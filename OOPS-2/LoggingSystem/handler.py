from log_record import Level, LogFormatter, LogRecord

class Handler:
    def __init__(self, level = Level.DEBUG, formatter= None) -> None:
        self.level = level
        self.formatter = formatter or LogFormatter()

    def handle(self, record: LogRecord):
        self.emit(record)

    def emit(self, record: LogRecord):
        raise NotImplementedError
    
class ConsoleHandler(Handler):
    def emit(self, record: LogRecord):
        line = self.formatter.format(record)
        print(line)

class FileHandler(Handler):
    def __init__(self, filename="App.log", level=Level.DEBUG, formatter=None) -> None:
        super().__init__(level, formatter)
        self.filename = filename if filename else "."

    def emit(self, record: LogRecord):
        line = self.formatter.format(record)

        with open(self.filename, mode='a', encoding='utf=8') as f:
            f.write(line + '\n')

        

