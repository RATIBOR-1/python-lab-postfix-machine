from logic.translator import PostfixTranslator


class Menu:
    """
    Пользовательское меню программы.
    """

    def run(self):
        """
        Запускает циклическое меню.
        """
        while True:
            print('\n===== МЕНЮ =====')
            print('1. Перевести выражение')
            print('0. Выход')

            choice = input(
                'Выберите пункт: '
            ).strip()

            if choice == '1':
                self.translate_expression()

            elif choice == '0':
                print('Работа завершена.')
                break

            else:
                print(
                    'Ошибка: такого пункта нет.'
                )

    @staticmethod
    def translate_expression():
        """
        Перевод выражения.
        """
        expression = input(
            'Введите постфиксное выражение: '
        )

        try:
            translator = PostfixTranslator()

            commands = translator.translate(
                expression
            )

            print('\nИнструкции:\n')

            for command in commands:
                print(command)

        except ValueError as error:
            print(f'Ошибка: {error}')

        except Exception as error:
            print(
                f'Непредвиденная ошибка: '
                f'{error}'
            )