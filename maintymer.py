import time
import sys
import os


def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


def format_time(seconds):
    hours = seconds // 3600
    minutes = (seconds % 3600) // 60
    secs = seconds % 60
    return f"{hours:02d}:{minutes:02d}:{secs:02d}"


def countdown_timer(total_seconds):
    clear_screen()
    try:
        end_time = time.time() + total_seconds

        while True:
            current_time = time.time()
            remaining = int(end_time - current_time)

            if remaining <= 0:
                break

            sys.stdout.write(f"\rОсталось: {format_time(remaining)}")
            sys.stdout.flush()

            time.sleep(1)


        print(f"\n\n{'=' * 40}")
        print("ВРЕМЯ ВЫШЛО")
        print("=" * 40)


    except KeyboardInterrupt:
        print("\n\nТаймер остановлен пользователем")
        return


def main():
    clear_screen()

    while True:
        try:
            print("\nВведите время для отсчета:")
            print("Примеры: 90, 1:30, 0:2:30")
            print("Введите 'выход' для завершения")

            user_input = input("\n>>> ").strip().lower()

            if user_input == 'выход':
                print("Программа завершена")
                break

            parts = user_input.split(':')

            if len(parts) == 1:
                total_seconds = int(parts[0])
            elif len(parts) == 2:
                total_seconds = int(parts[0]) * 60 + int(parts[1])
            elif len(parts) == 3:
                total_seconds = int(parts[0]) * 3600 + int(parts[1]) * 60 + int(parts[2])
            else:
                print("Неверный формат времени")
                continue

            if total_seconds <= 0:
                print("Время должно быть положительным")
                continue

            print(f"\nЗапуск таймера на {total_seconds} секунд(ы)...")
            time.sleep(2)

            countdown_timer(total_seconds)

            print("\nХотите запустить еще один таймер? (да/нет)")
            choice = input(">>> ").strip().lower()
            if choice not in ['да', 'yes']:
                print("Программа завершена")
                break

        except ValueError:
            print("Введите корректное число")
        except KeyboardInterrupt:
            print("\n\nПрограмма завершена.")
            break



if __name__ == "__main__":
    main()
