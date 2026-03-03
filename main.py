# Die Datei enthält Typ-Annotationen, um den Code
# lesbarer zu machen und Fehler zu vermeiden.

# Gültige Eingabewerte als Konstanten, damit sie nicht
# bei jedem Funktionsaufruf neu erstellt werden
YES_VALUES: list[str] = ['j', 'ja']
NO_VALUES: list[str] = ['n', 'nein']


def get_string() -> str:
    """
    Überprüft wiederholend die Benutzereingabe,
    bis ein Text eingegeben wird.
    :return: Formatierter String
    """
    # Führt den Code mindestens einmal aus
    while True:
        # strip() entfernt Leerzeichen am Anfang und Ende
        formatted_input = input().strip()
        # Wenn der Benutzer nichts oder Leerzeichen eingibt,
        # wird er aufgefordert, einen Namen einzugeben
        if formatted_input == "":
            prompt = 'Bitte gib einen Namen ein.'
            continue
        # capitalize() wandelt den ersten Buchstaben des Strings in
        # einen Großbuchstaben um und alle anderen in Kleinbuchstaben
        return formatted_input.capitalize()


def get_yes_no_value(yes_values: list[str],
                     no_values: list[str]) -> str:
    """
    Überprüft wiederholend die Benutzereingabe,
    bis ein gültiger Ja-/Nein-Wert eingegeben wird.
    :param yes_values: gültige Eingabewerte für "ja"
    :param no_values: gültige Eingabewerte für "nein"
    :return: validierte Eingabe
    """

    # lower() wandelt den String in Kleinbuchstaben um
    def format_input() -> str:
        """
        Gibt eine formatierte Benutzereingabe zurück
        """
        return input().strip().lower()

    formatted_input = format_input()
    # Führt den Code aus, solange der input-Wert nicht
    # in einer der beiden Listen enthalten ist
    while (formatted_input not in yes_values
           and formatted_input not in no_values):
        # Greift auf das jeweils erste Listenelement zu
        print(f'Bitte gib [{yes_values[0]}] '
              f'oder [{no_values[0]}] ein.')
        formatted_input = format_input()
    return formatted_input


def answered_yes() -> bool:
    """
    :return: True bei Eingabe von Ja, False bei Eingabe von Nein
    """
    return (get_yes_no_value(YES_VALUES, NO_VALUES)
            in YES_VALUES)


def get_positive_float(prompt: str) -> float:
    """
    Überprüft wiederholend die Benutzereingabe,
    bis eine gültige positive Zahl eingegeben wird.
    :param prompt: Eingabeaufforderung
    :return: positive Gleitkommazahl
    """
    while True:
        cleaned_input = input(prompt).strip()
        try:
            # Ersetzt das Komma durch einen Punkt und
            # konvertiert das Ergebnis in einen Float
            input_value: float = float(cleaned_input.replace(',', '.'))
        except ValueError:
            # Wenn der Input nicht in einen Float konvertiert
            # werden kann, wird eine Fehlermeldung ausgegeben
            print('Bitte gib eine Zahl ein.')
            # Führt die Schleife erneut aus
            continue
        # Prüft, ob der Input positiv ist
        if input_value <= 0:
            print('Bitte gib eine Zahl ein, die größer als 0 ist.')
            continue
        return input_value


def format_float(float_value: float) -> str:
    """
    Formatiert eine Gleitkommazahl mit zwei
    Nachkommastellen und Komma als Trennzeichen
    :param float_value: Gleitkommazahl
    :return: formatierter String
    """
    # .2f rundet auf zwei Nachkommastellen,
    # .replace() ersetzt den Punkt durch ein Komma
    return f'{float_value:.2f}'.replace('.', ',')


def get_area() -> float:
    """
    Erfasst Länge und Breite von einer oder mehreren
    Teilflächen und berechnet daraus die Gesamtfläche
    :return: Gesamtfläche
    """
    print('Beginnen wir mit der ersten Teilfläche.')
    # Variable, um die Teilflächen zu addieren
    area: float = 0
    while True:
        length: float = get_positive_float('Länge in m: ')
        width: float = get_positive_float('Breite in m: ')
        # Teilfläche berechnen und zur Gesamtfläche addieren
        area += length * width
        print('Ich habe die Fläche erfasst.')
        # Die Schleife wird beendet, wenn der Benutzer Nein eingibt
        print('Willst du eine weitere Teilfläche hinzufügen? [j/n]')
        if not answered_yes():
            break
    return area


def main() -> None:
    # Das Dictionary speichert Raumnamen
    # als Key und Raumflächen als Value
    rooms: dict[str, float] = {}
    while True:
        print('Welchen Raum möchtest du erfassen?')
        # get_string() gibt die validierte Benutzereingabe zurück
        room_name: str = get_string()
        # get_area() gibt die Gesamtfläche zurück
        room_area: float = get_area()
        # Speichert ein Key-Value-Pair mit room_name als Key
        # und room_area als Value im Dictionary
        rooms[room_name] = room_area
        print(f'Ich habe folgende Werte gespeichert: '
              # Gibt den Raumnamen und die formatierte Fläche aus
              f'{room_name}: {format_float(room_area)} m²')
        print('Möchtest du einen weiteren Raum erfassen? [j/n]')
        # Die Schleife wird beendet, wenn der Benutzer Nein eingibt
        if not answered_yes():
            break

    print('Übersicht aller Raumflächen:')
    # rooms.items() gibt alle Key-Value-Pairs des Dictionaries zurück
    # Entpackt jedes Key-Value-Pair in separate Variablen
    for key, value in rooms.items():
        # Gibt den Raumnamen und die formatierte Fläche aus
        print(f'{key}: {format_float(value)} m²')

    # sum() addiert alle Werte des Dictionaries
    total_floor_area: float = sum(rooms.values())
    # Gibt die formatierte Gesamtfläche aus
    print(f'Gesamtfläche: {format_float(total_floor_area)} m²')
    print('Willst du eine neue Einheit erfassen? [j/n]')
    if answered_yes():
        # Führt das Programm ohne Begrüßungstext erneut aus
        main()


# |---------------|
# | Programmstart |
# |---------------|

print('''~~^~^~~
Hallo! Ich bin Mizu, dein Vermessungsassistent.
Ich unterstütze dich dabei, Raumflächen zu erfassen und zu berechnen.
Du kannst pro Raum eine oder mehrere Flächen hinzufügen. Legen wir los!''')

main()

print('''Bis bald!
~~^~^~~''')
