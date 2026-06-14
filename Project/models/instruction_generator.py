class InstructionGenerator:
    """
    Генератор команд абстрактной вычислительной машины.
    """

    def __init__(self):
        self.instructions = []
        self.temp_counter = 1

    def add(self, command):
        """
        Добавляет команду.
        """
        self.instructions.append(command)

    def next_temp(self):
        """
        Создаёт новую временную переменную.
        """
        name = f'T{self.temp_counter}'
        self.temp_counter += 1
        return name