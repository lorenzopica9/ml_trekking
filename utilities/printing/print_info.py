import math

def printinfo(text):
    if not isinstance(text, str):
        raise TypeError('printinfo only accepts strings as arguments.')
    if text == '':
        print('#' * 100 + '\n')
    else:
        print('#' * math.floor((100 - len(text) - 2)/2) + ' ' + text + ' ' + '#' * math.ceil((100 - len(text) - 2)/2))


def print_to_file(file, text):
    print(text)
    with open(file, 'a', encoding='utf-8') as f:
        f.write(text + '\n')
