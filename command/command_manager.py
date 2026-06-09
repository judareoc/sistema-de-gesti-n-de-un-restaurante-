class CommandManager:

    def __init__(self):
        self.history = []

    def ejecutar(self, command):
        command.execute()
        self.history.append(command)

    def undo(self):
        if not self.history:
            print("No hay acciones para deshacer")
            return

        command = self.history.pop()
        command.undo()