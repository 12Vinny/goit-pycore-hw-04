def get_cats_info(path):
    cats_list = []
    
    try:
        with open(path, 'r', encoding='utf-8') as file:
            for line in file:
                line = line.strip()
                
                if not line:
                    continue
                
                try:
                    cat_data = line.split(',')
                    
                    if len(cat_data) == 3:
                        cat_info = {
                            "id": cat_data[0],
                            "name": cat_data[1],
                            "age": cat_data[2]
                        }
                        cats_list.append(cat_info)
                    else:
                        print(f"Попередження: рядок '{line}' має неправильний формат.")
                        
                except Exception as e:
                    print(f"Помилка при обробці рядка '{line}': {e}")
                    
        return cats_list

    except FileNotFoundError:
        print(f"Помилка: файл '{path}' не знайдено.")
        return []
    except Exception as e:
        print(f"Виникла помилка при читанні файлу: {e}")
        return []

if __name__ == "__main__":
    test_file = "cats_file.txt"
    with open(test_file, "w", encoding="utf-8") as f:
        f.write("60b90c1c13067a15887e1ae1,Tayson,3\n")
        f.write("60b90c2413067a15887e1ae2,Vika,1\n")
        f.write("60b90c2e13067a15887e1ae3,Barsik,2\n")
        f.write("60b90c3b13067a15887e1ae4,Simon,12\n")
        f.write("60b90c4613067a15887e1ae5,Tessi,5\n")

    cats_info = get_cats_info(test_file)
    print(cats_info)
    
    for cat in cats_info:
        print(cat)