tasks = []

while True:
    command = input("Введите команду: ")

    if command == "добавить":
        task = input("Введите задачу: ")
        tasks.append({"название": task, "выполнено": False})
        print("Задача добавлена!")

    elif command == "список":
        if len(tasks) == 0:
            print("Задач нет.")
        else:
            for i in range(len(tasks)):
                print(i + 1, tasks[i]["название"], tasks[i]["выполнено"])

    elif command == "удалить":
        number = int(input("Введите номер задачи: "))
        tasks.pop(number - 1)
        print("Задача удалена!")

    elif command == "выполнить":
        number = int(input("Введите номер задачи: "))
        tasks[number - 1]["выполнено"] = True
        print("Задача выполнена!")

    elif command == "выход":
        print("До свидания!")
        break

    else:
        print("Неизвестная команда")
