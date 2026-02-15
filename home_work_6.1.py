def total_salary(path):
    total_salary = 0
    count = 0
    
    try:
        with open(path, 'r', encoding='utf-8') as file:
            for line in file:
                line = line.strip()
                
                if not line:
                    continue
                
                try:
                    name, salary_str = line.split(',')
                    total_salary += int(salary_str)
                    count += 1
                except ValueError:
                    print(f"Попередження: некоректні дані у рядку: '{line}'")
                    continue

        if count == 0:
            return 0, 0
        
        average_salary = total_salary / count
        
        return total_salary, average_salary

    except FileNotFoundError:
        print(f"Помилка: файл за шляхом '{path}' не знайдено.")
        return 0, 0
    except Exception as e:
        print(f"Виникла непередбачувана помилка: {e}")
        return 0, 0

if __name__ == "__main__":
    test_filename = "test_salary.txt"
    with open(test_filename, "w", encoding="utf-8") as f:
        f.write("Alex Korp,3000\n")
        f.write("Nikita Borisenko,2000\n")
        f.write("Sitarama Raju,1000\n")

    total, average = total_salary(test_filename)
    
    if total:
        print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")