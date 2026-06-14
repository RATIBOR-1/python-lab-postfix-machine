from structures.stack import Stack
from models.instruction_generator import InstructionGenerator


class PostfixTranslator:
    """
    Переводит постфиксное выражение
    в набор инструкций машины.
    """

    def __init__(self):
        self.generator = InstructionGenerator()

    @staticmethod
    def is_operand(symbol):
        """
        Проверяет, является ли символ операндом.
        """
        return symbol.isalpha()

    @staticmethod
    def get_command(operation):
        """
        Возвращает мнемонику операции.
        """
        commands = {
            '+': 'AD',
            '-': 'SB',
            '*': 'ML',
            '/': 'DV'
        }

        return commands[operation]

    def translate(self, expression):
        """
        Выполняет перевод выражения.
        """
        expression = expression.replace(' ', '')

        if not expression:
            raise ValueError('Пустое выражение.')

        stack = Stack()

        for symbol in expression:

            if self.is_operand(symbol):
                stack.push(symbol)
                continue

            if symbol not in '+-*/':
                raise ValueError(
                    f'Недопустимый символ: {symbol}'
                )

            if stack.size() < 2:
                raise ValueError(
                    'Некорректное постфиксное выражение.'
                )

            right = stack.pop()
            left = stack.pop()

            self.generator.add(f'LD {left}')
            command = self.get_command(symbol)
            self.generator.add(
                f'{command} {right}'
            )

            temp = self.generator.next_temp()
            self.generator.add(f'ST {temp}')

            stack.push(temp)

        if stack.size() != 1:
            raise ValueError(
                'Некорректное постфиксное выражение.'
            )

        result = stack.pop()

        if result.startswith('T'):
            self.generator.add(f'LD {result}')

        return self.generator.instructions