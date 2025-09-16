import os
import csv
from random import randint as gen

os.system('cls')

def write():

    os.system('cls')
    print('Вы выбрали запись. Учтите, программа только создаст новый каталог или добавит новые слова в сохраненный, даже если они уже существуют.')
    print('Выбор файла будет дальше.')

    word_arr = []

    while (True):

        termin = input('введите Термин. Если хотите остановить запись введите "stop": ')

        if (termin.lower() == 'stop'):

            os.system('cls')
            break


        word_definition = input('введите определение: ')
        category = input('Ввведите категорию: ')
        
        word_triple = [termin, word_definition, category]
        word_arr.append(word_triple)

    file_name = input('Введите имя файла: ')
    file_name = file_name + '.csv'
    
    if ((not os.path.exists(file_name)) or (os.path.getsize(file_name) == 0)):

        with open(file_name, 'w', encoding='utf-8', newline='') as file:

            writer = csv.writer(file)
            writer.writerow(['termin', 'word_definition', 'category'])

            for elem in word_arr:

                writer.writerow(elem)
        
        print(f'Каталог создан\n ')
    
    else:
        with open(file_name, 'a', encoding='utf-8', newline='') as file:

            writer = csv.writer(file)

            for elem in word_arr:

                writer.writerow(elem)
        
        print(f'В каталог добавлены слова\n ')


def repeat():

    os.system('cls')
    print('Вы выбрали повторение. Программа откроет файл что вы выберете и случайно выберет от туда значения Терминов.')
    
    while (True):
        file_name = input('Введите имя каталога: ')
        file_name = file_name + '.csv'

        if (not os.path.exists(file_name)):

            print('Каталога не существует')

        elif ((os.path.getsize(file_name) == 0)):

            print('Каталог пуст')
        
        else:
            
            break

    category_arr = []

    with open(file_name, 'r', encoding='utf-8') as file:

        reader = csv.reader(file)

        for row in reader:

            category_arr.append(row[2])

        category_arr.pop(0)
        category_arr = set(category_arr)
        category = input(f'Введите категорию с которой хотите переводить: all, {category_arr}\n')

    word_arr = []
    os.system('cls')

    with open(file_name, 'r', encoding='utf-8') as file:

        reader = csv.reader(file)

        if (category.lower() == 'all'):

            for row in reader:

                word_arr.append(row)
            word_arr.pop(0)
        
        else:
            
            for row in reader:
                
                if (row[2].lower() == category.lower()):

                    word_arr.append(row)
    
    while (len(word_arr) > 0):

        number = gen(1, len(word_arr)) - 1
        triple = word_arr[number]

        print(f'Слово соответствующее значению: {triple[1]}')
        translate_answer = input('Перевод: ')
        
        if (translate_answer.lower() == (triple[0]).lower()):

            print('Правильно!\n')
            word_arr.pop(number)
        
        else: 

            print(f'неправильно! Правильный ответ: {triple[0]}\n')
            word_arr.pop(number)


print('Привет, это программа для запоминания терминов')

while (True):

    print('Вы хотите создать новый каталог или открыть существующий?')

    answer = input(f'Введите "Записать" или "Повторить" или "Выход"\n').lower()

    if (answer == 'записать'):

        write()

    elif (answer == 'повторить'):
        repeat()
        
    
    elif (answer == 'выход'):

        break

    else:

        print(f'\nТакой команды не существует, давайте попробуем снова.\n') 