YES_VALUES: list[str] = ['j', 'ja']
NO_VALUES: list[str] = ['n', 'nein']


def get_yes_no_value(user_input: str,
                     yes_values: list[str],
                     no_values: list[str]) -> str:
    input_value = user_input.strip().lower()
    while input_value not in yes_values and input_value not in no_values:
        print(f'Bitte gib [{yes_values[0]}] '
              f'oder [{no_values[0]}] ein.')
        input_value: str = input()
    return input_value


def answered_yes() -> bool:
    return get_yes_no_value(
        input(), YES_VALUES, NO_VALUES) in YES_VALUES


def get_positive_float(question: str) -> float:
    while True:
        cleaned_input = input(question).strip()
        try:
            input_value: float = float(cleaned_input.replace(',', '.'))
        except ValueError:
            print('Bitte gib eine Zahl ein.')
            continue
        if input_value <= 0:
            print('Bitte gib eine Zahl ein, die größer als 0 ist.')
            continue
        return input_value


def format_float(float_value: float) -> str:
    return f'{float_value:.2f}'.replace('.', ',')


def get_area() -> float:
    print('Beginnen wir mit der ersten Teilfläche.')
    area: float = 0
    while True:
        length: float = get_positive_float('Länge in m: ')
        width: float = get_positive_float('Breite in m: ')
        area += length * width
        print('Ich habe die Fläche erfasst.')
        print('Willst du eine weitere Teilfläche hinzufügen? [j/n]')
        if not answered_yes():
            break
    return area


is_adding_room: bool = True
rooms: dict[str, float] = {}

print('''Hallo! Ich bin Mizu, dein Vermessungsassistent.
Ich unterstütze dich dabei, Raumflächen zu erfassen und zu berechnen.
Du kannst pro Raum eine oder mehrere Flächen hinzufügen.
Lass uns loslegen!''')

while True:
    print('Welchen Raum möchtest du erfassen?')
    room_name: str = input().capitalize()
    room_area: float = get_area()
    rooms[room_name] = room_area
    print(f'Ich habe folgende Werte gespeichert: {room_name}: {format_float(room_area)} m²')
    print('Möchtest du einen weiteren Raum erfassen? [j/n]')
    if answered_yes():
        break

print('Übersicht aller Raumflächen:')
for key, value in rooms.items():
    print(f'{key}: {format_float(value)} m²')

total_floor_area: float = sum(rooms.values())
print(f'''Die Gesamtfläche beträgt {format_float(total_floor_area)} m²
Bis bald!''')
