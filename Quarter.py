s = 0
middle1 = middle2 = middle3 = middle4 = 0

while True:
    try:
        quarters = int(input("╠Четверти: "))
        if 4 >= quarters >= 1:
            for i in range(quarters):
                s += 1
                wm = input("╠Вставьте ваши оценки за ваши четверти поочередно без пробелов.\n>> ")
                marks = [int(m) for m in wm if m.isdigit() and 2 <= int(m) <= 5]
                if marks:
                    length = len(marks)
                    current = round(sum(marks) / length, 2)
                    print(f"╠Средний балл за {s} четверть: {current}\n╠Итоговая оценка: {int(round(current, 0))}\n"
                          f"╠Всего оценок: {length}")
                    if s == 1:
                        middle1 = current
                    elif s == 2:
                        middle2 = current
                    elif s == 3:
                        middle3 = current
                    elif s == 4:
                        middle4 = current
                    csum = middle1 + middle2 + middle3 + middle4

            print(f"╠Годовая оценка за {s} четверти = {round(csum / quarters, 0)}")

        else:
            print("╠Вставте число от 1 до 4.")
        break
    except ValueError or KeyboardInterrupt:
        print("╠Вставьте число от 1 до 4.")
