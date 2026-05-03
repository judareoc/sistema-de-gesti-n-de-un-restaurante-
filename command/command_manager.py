class CommandManager:

    def __init__(self):
        self.history = []

    def ejecutar(self, command):
        command.execute()
        self.history.append(command)

    def deshacer(self):
        if self.history:
            cmd = self.history.pop()
            cmd.undo()