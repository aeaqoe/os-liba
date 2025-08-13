import os


class WorkInDirectory:
    def __init__(self):
        self.actions = {
            1: "Добавить директорию",
            2: "Удалить директорию",
            3: "Переименовать директорию",
            4: "Сделать папку на рабочем столе",
            5: "переименовать папку на рабочем столе"
        }

    def make_a_directory(self):
        a = input('Введите название директории: ')
        os.mkdir(a)
        print(f"Директория '{a}' создана")

    def delete_a_directory(self):
        q = input('Введите название директории: ')
        os.rmdir(q)
        print(f"Директория '{q}' удалена")

    def rename_directory(self):
        s = input('Введите изначальное название директории: ')
        f = input('Введите новое название: ')
        os.rename(s, f)
        print(f"Директория переименована в '{f}'")

    def makeDirectory(self):
        desktop = os.path.join(os.path.expanduser("~"), "Desktop")
        name = input("Введите название папки: ")
        path = os.path.join(desktop, name)

        try:
            if not os.path.exists(path):
                os.mkdir(path)
                print(f"Папка '{name}' успешно создана на рабочем столе")
            else:
                print("Папка уже существует")
        except Exception as e:
            print(f"Произошла ошибка: {e}")

    def renameindesctop(self):
        desktop = os.path.join(os.path.expanduser("~"), "Desktop")
        old_name = input("Введите текущее название папки: ")
        new_name = input("Введите новое название папки: ")
        old_path = os.path.join(desktop, old_name)
        new_path = os.path.join(desktop, new_name)

        try:
            os.rename(old_path, new_path)
            print(f'папка {old_path} успешно переименована в {new_path}')
        except FileNotFoundError:
            print('данная папка не найдена ((((((')
        except FileExistsError:
            print('такая уже существует')

    def run(self):
        while True:
            print("\nДоступные действия:")
            for num, action in self.actions.items():
                print(f"{num}. {action}")
            print("0. Выход")

            try:
                user = int(input("Что вы хотите сделать? (0-5): "))

                if user == 0:
                    print("Программа завершена.")
                    break
                elif user == 1:
                    self.make_a_directory()
                elif user == 2:
                    self.delete_a_directory()
                elif user == 3:
                    self.rename_directory()
                elif user == 4:
                    self.makeDirectory()
                elif user == 5:
                    self.renameindesctop()
                else:
                    print("Неверный выбор! Введите число от 0 до 5.")
            except ValueError:
                print("Ошибка! Введите число от 0 до 5.")



manager = WorkInDirectory()
manager.run()