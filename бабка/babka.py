import random  # 

def get_random_year():
    """
    Функция, которая возвращает случайный год
    в диапазоне от 1930 до 1950 включительно
    """
    return random.randint(1930, 1950)

def main():
    """
    Основная функция программы
    """
    goodbye_counter = 0
    
    print("ЧЕГО СКАЗАТЬ-ТО ХОТЕЛ, МИЛОК?!")
    
    while True:
        user_text = input("> ").strip()
        
        if user_text == "":
            continue
        
        if user_text == "ПОКА!":
            goodbye_counter += 1 
            
            if goodbye_counter == 3:
                print("ДО СВИДАНИЯ, МИЛЫЙ!")
                break  
            else:
                random_year = get_random_year()
                print(f"НЕТ, НИ РАЗУ С {random_year} ГОДА!")
        
        elif user_text.isupper():
            goodbye_counter = 0
            random_year = get_random_year()
            print(f"НЕТ, НИ РАЗУ С {random_year} ГОДА!")
        
        else:
            goodbye_counter = 0
            print("АСЬ?! ГОВОРИ ГРОМЧЕ, ВНУЧЕК!")

if name == "__main__":
    main()
