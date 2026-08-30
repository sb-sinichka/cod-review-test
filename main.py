tasks = []

while True:
    command = input("Введите команду: ")

    if command == "добавить":
        task = input("Введите задачу: ")
        priority = input("Приоритет (низкий/средний/высокий): ")

        if priority == "":
            priority = "средний"

        tasks.append({
            "название": task,
            "выполнено": False,
            "приоритет": priority
        })

        print("Задача добавлена!")

    elif command == "список":
        if len(tasks) == 0:
            print("Задач нет.")
        else:
            for i in range(len(tasks)):
                task = tasks[i]
                print(
                    str(i + 1) + ".",
                    task["название"],
                    "-",
                    "ВЫПОЛНЕНО" if task["выполнено"] else "НЕ ВЫПОЛНЕНО",
                    "- приоритет:",
                    task["приоритет"]
                )

    elif command == "удалить":
        number = int(input("Введите номер задачи: "))

        if number > 0 and number <= len(tasks):
            tasks.pop(number - 1)
            print("Задача удалена!")
        else:
            print("Неверный номер задачи!")

    elif command == "выполнить":
        number = int(input("Введите номер задачи: "))

        if number > 0 and number <= len(tasks):
            tasks[number - 1]["выполнено"] = True
            print("Задача выполнена!")
        else:
            print("Неверный номер задачи!")

    elif command == "приоритет":
        number = int(input("Введите номер задачи: "))
        priority = input("Новый приоритет: ")

        if number > 0 and number <= len(tasks):
            tasks[number - 1]["приоритет"] = priority
            print("Приоритет изменён!")
        else:
            print("Неверный номер задачи!")

    elif command == "поиск":
        word = input("Введите текст для поиска: ")

        for task in tasks:
            if word.lower() in task["название"].lower():
                print(
                    task["название"],
                    "-",
                    task["приоритет"]
                )

    elif command == "статистика":
        completed = 0

        for task in tasks:
            if task["выполнено"]:
                completed += 1

        print("Всего задач:", len(tasks))
        print("Выполнено:", completed)
        print("Не выполнено:", len(tasks) - completed)

    elif command == "очистить":
        answer = input("Вы уверены? (да/нет): ")

        if answer == "да":
            tasks = []
            print("Все задачи удалены!")

    elif command == "выход":
        print("До свидания!")
        break

    else:
        print("Неизвестная команда")
