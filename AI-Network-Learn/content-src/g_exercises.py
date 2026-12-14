"""Hands-on Train exercises: Python programs (run in the browser) and a simulated Linux terminal."""
EXERCISES = {'en': [], 'de': []}

def ex(id, topic, diff, typ, shared, de, en):
    for lang, L in (('de', de), ('en', en)):
        e = dict(id=id, topicId=topic, difficulty=diff, type=typ, **shared)
        e.update({k: v for k, v in L.items() if k != 'override'})
        e.update(L.get('override', {}))
        EXERCISES[lang].append(e)

def T(name, **kw): return dict(name=name, **kw)

# ---------------------------------------------------------------- Python
ex('py-hello', 'python', 'easy', 'python', dict(inputs=[]),
 de=dict(title='Hallo, Welt!', description='Dein erstes Python-Programm: Text auf dem Bildschirm ausgeben.',
   question='Schreib ein Programm, das genau diesen Text ausgibt:\n\nHallo, Welt!',
   starter='# Gib mit print() einen Text aus\n',
   tests=[T('Ausgabe ist „Hallo, Welt!“', stdout='Hallo, Welt!')],
   hints=['Mit print("...") gibst du Text aus.', 'Achte auf das Komma und das Ausrufezeichen.'],
   solution=['print() gibt alles aus, was in den Klammern steht.', 'Text steht in Python in Anführungszeichen.'],
   solutionCode='print("Hallo, Welt!")'),
 en=dict(title='Hello, World!', description='Your first Python program: print text to the screen.',
   question='Write a program that prints exactly this text:\n\nHello, World!',
   starter='# Use print() to output text\n',
   tests=[T('Output is "Hello, World!"', stdout='Hello, World!')],
   hints=['print("...") outputs text.', 'Watch the comma and the exclamation mark.'],
   solution=['print() outputs whatever is inside the brackets.', 'Text goes in quotes in Python.'],
   solutionCode='print("Hello, World!")'))

ex('py-greeting', 'python', 'easy', 'python', dict(inputs=['Ada']),
 de=dict(title='Begrüßung mit Eingabe', description='Lies mit input() einen Namen ein und begrüße die Person.',
   question='Frag mit input() nach einem Namen. Gib dann „Hallo, NAME!“ aus.\n\nBeispiel: Eingabe Ada → Ausgabe Hallo, Ada!',
   starter='name = input("Wie heißt du? ")\n# Gib jetzt die Begrüßung aus\n',
   tests=[T('Eingabe „Ada“', inputs=['Ada'], stdout='Hallo, Ada!'), T('Eingabe „Linus“', inputs=['Linus'], stdout='Hallo, Linus!')],
   hints=['input() gibt den eingetippten Text zurück.', 'Mit einem f-String geht es am einfachsten: f"Hallo, {name}!"'],
   solution=['input() wartet auf eine Eingabe und speichert sie in der Variable name.', 'Ein f-String setzt den Wert von name in den Text ein.'],
   solutionCode='name = input("Wie heißt du? ")\nprint(f"Hallo, {name}!")'),
 en=dict(title='Greeting with input', description='Read a name with input() and greet the person.',
   question='Ask for a name with input(). Then print "Hello, NAME!".\n\nExample: input Ada → output Hello, Ada!',
   starter='name = input("What is your name? ")\n# Now print the greeting\n',
   tests=[T('Input "Ada"', inputs=['Ada'], stdout='Hello, Ada!'), T('Input "Linus"', inputs=['Linus'], stdout='Hello, Linus!')],
   hints=['input() returns the typed text.', 'An f-string makes it easy: f"Hello, {name}!"'],
   solution=['input() waits for input and stores it in the variable name.', 'An f-string inserts the value of name into the text.'],
   solutionCode='name = input("What is your name? ")\nprint(f"Hello, {name}!")'))

ex('py-celsius', 'python', 'easy', 'python', dict(tests=[T('celsius_to_fahrenheit(0) == 32', expr='celsius_to_fahrenheit(0)', expected='32'),
   T('celsius_to_fahrenheit(100) == 212', expr='celsius_to_fahrenheit(100)', expected='212'),
   T('celsius_to_fahrenheit(-40) == -40', expr='celsius_to_fahrenheit(-40)', expected='-40'),
   T('celsius_to_fahrenheit(37.5) == 99.5', expr='celsius_to_fahrenheit(37.5)', expected='99.5')]),
 de=dict(title='Temperatur-Umrechner', description='Deine erste eigene Funktion mit Rückgabewert.',
   question='Schreib eine Funktion celsius_to_fahrenheit(c), die Grad Celsius in Fahrenheit umrechnet.\n\nFormel: F = C × 9 / 5 + 32',
   starter='def celsius_to_fahrenheit(c):\n    # rechne hier und gib das Ergebnis mit return zurück\n    pass\n\n\nprint(celsius_to_fahrenheit(100))\n',
   hints=['Mit return gibt eine Funktion einen Wert zurück.', 'return c * 9 / 5 + 32'],
   solution=['Die Funktion bekommt c als Parameter.', 'Sie rechnet die Formel aus und gibt das Ergebnis mit return zurück.'],
   solutionCode='def celsius_to_fahrenheit(c):\n    return c * 9 / 5 + 32'),
 en=dict(title='Temperature converter', description='Your first own function with a return value.',
   question='Write a function celsius_to_fahrenheit(c) that converts degrees Celsius to Fahrenheit.\n\nFormula: F = C × 9 / 5 + 32',
   starter='def celsius_to_fahrenheit(c):\n    # calculate here and return the result\n    pass\n\n\nprint(celsius_to_fahrenheit(100))\n',
   hints=['return hands a value back from a function.', 'return c * 9 / 5 + 32'],
   solution=['The function receives c as a parameter.', 'It evaluates the formula and returns the result.'],
   solutionCode='def celsius_to_fahrenheit(c):\n    return c * 9 / 5 + 32'))

ex('py-even', 'python', 'easy', 'python', dict(tests=[T('is_even(4) == True', expr='is_even(4)', expected='True'),
   T('is_even(7) == False', expr='is_even(7)', expected='False'), T('is_even(0) == True', expr='is_even(0)', expected='True'),
   T('is_even(-3) == False', expr='is_even(-3)', expected='False')]),
 de=dict(title='Gerade oder ungerade?', description='Bedingungen und der Rest-Operator %.',
   question='Schreib eine Funktion is_even(n), die True zurückgibt, wenn n gerade ist, sonst False.',
   starter='def is_even(n):\n    pass\n\n\nprint(is_even(4), is_even(7))\n',
   hints=['n % 2 ist der Rest beim Teilen durch 2.', 'Bei geraden Zahlen ist der Rest 0: return n % 2 == 0'],
   solution=['% liefert den Rest einer Division.', 'Ist der Rest 0, ist die Zahl gerade. Der Vergleich == liefert direkt True oder False.'],
   solutionCode='def is_even(n):\n    return n % 2 == 0'),
 en=dict(title='Even or odd?', description='Conditions and the remainder operator %.',
   question='Write a function is_even(n) that returns True if n is even, otherwise False.',
   starter='def is_even(n):\n    pass\n\n\nprint(is_even(4), is_even(7))\n',
   hints=['n % 2 is the remainder after dividing by 2.', 'For even numbers the remainder is 0: return n % 2 == 0'],
   solution=['% gives the remainder of a division.', 'If the remainder is 0 the number is even. The comparison == already yields True or False.'],
   solutionCode='def is_even(n):\n    return n % 2 == 0'))

ex('py-average', 'python', 'easy', 'python', dict(tests=[T('average([1, 2, 3]) == 2', expr='average([1, 2, 3])', expected='2'),
   T('average([10, 20]) == 15', expr='average([10, 20])', expected='15'), T('average([2.5]) == 2.5', expr='average([2.5])', expected='2.5'),
   T('average([]) == 0', expr='average([])', expected='0')]),
 de=dict(title='Durchschnitt berechnen', description='Mit Listen rechnen.',
   question='Schreib eine Funktion average(numbers), die den Durchschnitt einer Liste von Zahlen zurückgibt.\n\nBei einer leeren Liste soll 0 herauskommen.',
   starter='def average(numbers):\n    pass\n\n\nprint(average([1, 2, 3]))\n',
   hints=['sum(numbers) addiert alle Zahlen, len(numbers) zählt sie.', 'Prüf zuerst mit if not numbers:, ob die Liste leer ist. Sonst teilst du durch 0.'],
   solution=['Ist die Liste leer, gib 0 zurück.', 'Sonst teile die Summe durch die Anzahl.'],
   solutionCode='def average(numbers):\n    if not numbers:\n        return 0\n    return sum(numbers) / len(numbers)'),
 en=dict(title='Calculate an average', description='Working with lists.',
   question='Write a function average(numbers) that returns the average of a list of numbers.\n\nAn empty list should give 0.',
   starter='def average(numbers):\n    pass\n\n\nprint(average([1, 2, 3]))\n',
   hints=['sum(numbers) adds all numbers, len(numbers) counts them.', 'Check if not numbers: first, otherwise you divide by 0.'],
   solution=['If the list is empty, return 0.', 'Otherwise divide the sum by the count.'],
   solutionCode='def average(numbers):\n    if not numbers:\n        return 0\n    return sum(numbers) / len(numbers)'))

calc_tests = [T("calculate(2, '+', 3) == 5", expr="calculate(2, '+', 3)", expected='5'), T("calculate(10, '-', 4) == 6", expr="calculate(10, '-', 4)", expected='6'),
   T("calculate(6, '*', 7) == 42", expr="calculate(6, '*', 7)", expected='42'), T("calculate(9, '/', 2) == 4.5", expr="calculate(9, '/', 2)", expected='4.5'),
   T("calculate(5, '/', 0) == None", expr="calculate(5, '/', 0)", expected='None'), T("calculate(1, '%', 1) == None", expr="calculate(1, '%', 1)", expected='None')]
ex('py-calculator', 'python', 'medium', 'python', dict(tests=calc_tests),
 de=dict(title='Taschenrechner', description='if / elif / else: je nach Rechenzeichen etwas anderes tun.',
   question="Schreib eine Funktion calculate(a, op, b). op ist eines der Zeichen '+', '-', '*' oder '/'.\n\nDie Funktion gibt das Ergebnis zurück. Bei einer Division durch 0 oder einem unbekannten Zeichen gibt sie None zurück.",
   starter="def calculate(a, op, b):\n    if op == '+':\n        return a + b\n    # ergänze die anderen Rechenarten\n\n\nprint(calculate(2, '+', 3))\nprint(calculate(9, '/', 2))\n",
   hints=["Nutz elif op == '-': usw. für die weiteren Fälle.", "Bei '/' prüfst du zuerst, ob b == 0 ist.", 'Steht am Ende kein return, gibt Python automatisch None zurück. Sauberer ist aber ein ausdrückliches return None.'],
   solution=['Prüf jedes Rechenzeichen mit if und elif.', 'Fang bei der Division den Fall b == 0 ab.', 'Für alles andere gib None zurück.'],
   solutionCode="def calculate(a, op, b):\n    if op == '+':\n        return a + b\n    elif op == '-':\n        return a - b\n    elif op == '*':\n        return a * b\n    elif op == '/':\n        if b == 0:\n            return None\n        return a / b\n    return None"),
 en=dict(title='Calculator', description='if / elif / else: do something different for each operator.',
   question="Write a function calculate(a, op, b). op is one of '+', '-', '*' or '/'.\n\nThe function returns the result. For a division by 0 or an unknown operator it returns None.",
   starter="def calculate(a, op, b):\n    if op == '+':\n        return a + b\n    # add the other operations\n\n\nprint(calculate(2, '+', 3))\nprint(calculate(9, '/', 2))\n",
   hints=["Use elif op == '-': and so on for the other cases.", "For '/' first check whether b == 0.", 'Without a return Python returns None automatically, but an explicit return None is clearer.'],
   solution=['Check each operator with if and elif.', 'Handle b == 0 for division.', 'Return None for anything else.'],
   solutionCode="def calculate(a, op, b):\n    if op == '+':\n        return a + b\n    elif op == '-':\n        return a - b\n    elif op == '*':\n        return a * b\n    elif op == '/':\n        if b == 0:\n            return None\n        return a / b\n    return None"))

fizz = '\n'.join('FizzBuzz' if i % 15 == 0 else 'Fizz' if i % 3 == 0 else 'Buzz' if i % 5 == 0 else str(i) for i in range(1, 16))
ex('py-fizzbuzz', 'python', 'medium', 'python', dict(tests=[T('Output 1 to 15', stdout=fizz)]),
 de=dict(title='FizzBuzz', description='Der Klassiker unter den Programmier-Übungen: Schleifen und Bedingungen.',
   question='Gib die Zahlen von 1 bis 15 aus, jede in einer eigenen Zeile. Aber:\n• durch 3 teilbar → statt der Zahl „Fizz“\n• durch 5 teilbar → „Buzz“\n• durch 3 und 5 teilbar → „FizzBuzz“',
   starter='for i in range(1, 16):\n    print(i)\n',
   hints=['range(1, 16) liefert 1 bis 15.', 'Prüf den Fall „durch 15 teilbar“ zuerst, sonst greift schon die 3er-Regel.'],
   solution=['Eine for-Schleife läuft über 1 bis 15.', 'Prüf zuerst i % 15 == 0, dann i % 3 == 0, dann i % 5 == 0.', 'Sonst gib die Zahl selbst aus.'],
   solutionCode="for i in range(1, 16):\n    if i % 15 == 0:\n        print('FizzBuzz')\n    elif i % 3 == 0:\n        print('Fizz')\n    elif i % 5 == 0:\n        print('Buzz')\n    else:\n        print(i)",
   override=dict(tests=[T('Ausgabe 1 bis 15', stdout=fizz)])),
 en=dict(title='FizzBuzz', description='The classic programming exercise: loops and conditions.',
   question='Print the numbers 1 to 15, each on its own line. But:\n• divisible by 3 → print "Fizz" instead\n• divisible by 5 → "Buzz"\n• divisible by 3 and 5 → "FizzBuzz"',
   starter='for i in range(1, 16):\n    print(i)\n',
   hints=['range(1, 16) yields 1 to 15.', 'Check "divisible by 15" first, otherwise the 3 rule fires first.'],
   solution=['A for loop runs over 1 to 15.', 'Check i % 15 == 0 first, then i % 3 == 0, then i % 5 == 0.', 'Otherwise print the number itself.'],
   solutionCode="for i in range(1, 16):\n    if i % 15 == 0:\n        print('FizzBuzz')\n    elif i % 3 == 0:\n        print('Fizz')\n    elif i % 5 == 0:\n        print('Buzz')\n    else:\n        print(i)"))

ex('py-password', 'python', 'medium', 'python', dict(tests=[T("is_strong('Sommer2026') == True", expr="is_strong('Sommer2026')", expected='True'),
   T("is_strong('kurz1A') == False  (too short)", expr="is_strong('kurz1A')", expected='False'),
   T("is_strong('allessklein1') == False  (no uppercase)", expr="is_strong('allessklein1')", expected='False'),
   T("is_strong('OhneZiffern') == False  (no digit)", expr="is_strong('OhneZiffern')", expected='False')]),
 de=dict(title='Passwort-Prüfer', description='Zeichen in einem Text untersuchen, passend zum Thema Authentifizierung.',
   question='Schreib eine Funktion is_strong(pw). Sie gibt True zurück, wenn das Passwort\n• mindestens 8 Zeichen lang ist,\n• mindestens eine Ziffer enthält und\n• mindestens einen Großbuchstaben enthält.\nSonst gibt sie False zurück.',
   starter='def is_strong(pw):\n    pass\n\n\nprint(is_strong("Sommer2026"))\n',
   hints=['len(pw) gibt die Länge zurück.', 'c.isdigit() und c.isupper() prüfen ein einzelnes Zeichen.', 'any(c.isdigit() for c in pw) ist True, wenn mindestens ein Zeichen eine Ziffer ist.'],
   solution=['Prüf die Länge mit len().', 'Prüf mit any(), ob eine Ziffer und ein Großbuchstabe vorkommen.', 'Verknüpf alle drei Bedingungen mit and.'],
   solutionCode='def is_strong(pw):\n    return (len(pw) >= 8\n            and any(c.isdigit() for c in pw)\n            and any(c.isupper() for c in pw))'),
 en=dict(title='Password checker', description='Inspect characters in a string, matching the authentication topic.',
   question='Write a function is_strong(pw). It returns True if the password\n• is at least 8 characters long,\n• contains at least one digit and\n• contains at least one uppercase letter.\nOtherwise it returns False.',
   starter='def is_strong(pw):\n    pass\n\n\nprint(is_strong("Summer2026"))\n',
   hints=['len(pw) returns the length.', 'c.isdigit() and c.isupper() check a single character.', 'any(c.isdigit() for c in pw) is True if at least one character is a digit.'],
   solution=['Check the length with len().', 'Use any() to check for a digit and an uppercase letter.', 'Combine all three conditions with and.'],
   solutionCode='def is_strong(pw):\n    return (len(pw) >= 8\n            and any(c.isdigit() for c in pw)\n            and any(c.isupper() for c in pw))'))

ex('py-wordcount', 'python', 'medium', 'python', dict(tests=[T("count_words('a b a') == {'a': 2, 'b': 1}", expr="count_words('a b a')", expected="{'a': 2, 'b': 1}"),
   T("count_words('Hallo hallo Welt') == {'hallo': 2, 'welt': 1}", expr="count_words('Hallo hallo Welt')", expected="{'hallo': 2, 'welt': 1}"),
   T("count_words('') == {}", expr="count_words('')", expected='{}')]),
 de=dict(title='Wörter zählen', description='Dictionaries: zu jedem Wort zählen, wie oft es vorkommt.',
   question='Schreib eine Funktion count_words(text). Sie gibt ein Dictionary zurück, das zu jedem Wort angibt, wie oft es vorkommt.\n\nGroß- und Kleinschreibung zählt nicht: „Hallo“ und „hallo“ sind dasselbe Wort. Speichere die Wörter kleingeschrieben.',
   starter='def count_words(text):\n    counts = {}\n    # gehe jedes Wort durch und zähle es\n    return counts\n\n\nprint(count_words("Hallo hallo Welt"))\n',
   hints=['text.lower().split() liefert eine Liste der Wörter in Kleinbuchstaben.', 'counts.get(wort, 0) liefert den bisherigen Zähler oder 0.'],
   solution=['Mach den Text klein und zerlege ihn mit split() in Wörter.', 'Erhöh für jedes Wort den Zähler im Dictionary um 1.'],
   solutionCode='def count_words(text):\n    counts = {}\n    for word in text.lower().split():\n        counts[word] = counts.get(word, 0) + 1\n    return counts'),
 en=dict(title='Count words', description='Dictionaries: count how often each word appears.',
   question='Write a function count_words(text). It returns a dictionary that says how often each word appears.\n\nCase does not matter: "Hello" and "hello" are the same word. Store the words in lowercase.',
   starter='def count_words(text):\n    counts = {}\n    # go through every word and count it\n    return counts\n\n\nprint(count_words("Hello hello world"))\n',
   hints=['text.lower().split() gives a list of lowercase words.', 'counts.get(word, 0) returns the current count or 0.'],
   solution=['Lowercase the text and split it into words.', 'For each word increase its counter in the dictionary by 1.'],
   solutionCode='def count_words(text):\n    counts = {}\n    for word in text.lower().split():\n        counts[word] = counts.get(word, 0) + 1\n    return counts',
   override=dict(tests=[T("count_words('a b a') == {'a': 2, 'b': 1}", expr="count_words('a b a')", expected="{'a': 2, 'b': 1}"),
     T("count_words('Hello hello world') == {'hello': 2, 'world': 1}", expr="count_words('Hello hello world')", expected="{'hello': 2, 'world': 1}"),
     T("count_words('') == {}", expr="count_words('')", expected='{}')])))

ex('py-json', 'python', 'medium', 'python', dict(tests=[T('Berlin → 4.5', expr='get_temperature(\'{"city": "Berlin", "temp_c": 4.5}\')', expected='4.5'),
   T('Rome → 17', expr='get_temperature(\'{"city": "Rome", "temp_c": 17}\')', expected='17')]),
 de=dict(title='API-Antwort auslesen', description='JSON parsen, so wie bei jeder echten Web-API.',
   question='Eine Wetter-API antwortet mit JSON-Text wie\n{"city": "Berlin", "temp_c": 4.5}\n\nSchreib eine Funktion get_temperature(json_text), die daraus die Temperatur (temp_c) als Zahl zurückgibt.',
   starter='import json\n\n\ndef get_temperature(json_text):\n    pass\n\n\nprint(get_temperature(\'{"city": "Berlin", "temp_c": 4.5}\'))\n',
   hints=['json.loads(text) wandelt JSON-Text in ein Python-Dictionary um.', 'Auf einen Wert greifst du mit daten["temp_c"] zu.'],
   solution=['json.loads() parst den Text in ein Dictionary.', 'Gib den Wert unter dem Schlüssel "temp_c" zurück.'],
   solutionCode='import json\n\n\ndef get_temperature(json_text):\n    data = json.loads(json_text)\n    return data["temp_c"]'),
 en=dict(title='Read an API response', description='Parse JSON, just like with any real web API.',
   question='A weather API answers with JSON text like\n{"city": "Berlin", "temp_c": 4.5}\n\nWrite a function get_temperature(json_text) that returns the temperature (temp_c) as a number.',
   starter='import json\n\n\ndef get_temperature(json_text):\n    pass\n\n\nprint(get_temperature(\'{"city": "Berlin", "temp_c": 4.5}\'))\n',
   hints=['json.loads(text) turns JSON text into a Python dictionary.', 'Access a value with data["temp_c"].'],
   solution=['json.loads() parses the text into a dictionary.', 'Return the value under the key "temp_c".'],
   solutionCode='import json\n\n\ndef get_temperature(json_text):\n    data = json.loads(json_text)\n    return data["temp_c"]'))

ex('py-prime', 'python', 'hard', 'python', dict(tests=[T('is_prime(2) == True', expr='is_prime(2)', expected='True'), T('is_prime(17) == True', expr='is_prime(17)', expected='True'),
   T('is_prime(1) == False', expr='is_prime(1)', expected='False'), T('is_prime(21) == False', expr='is_prime(21)', expected='False'),
   T('is_prime(7919) == True', expr='is_prime(7919)', expected='True'), T('[n for n in range(20) if is_prime(n)]', expr='[n for n in range(20) if is_prime(n)]', expected='[2, 3, 5, 7, 11, 13, 17, 19]')]),
 de=dict(title='Primzahlen', description='Schleifen mit frühem Abbruch.',
   question='Schreib eine Funktion is_prime(n), die True zurückgibt, wenn n eine Primzahl ist.\n\nEine Primzahl ist größer als 1 und nur durch 1 und sich selbst teilbar.',
   starter='def is_prime(n):\n    pass\n\n\nprint([n for n in range(20) if is_prime(n)])\n',
   hints=['Zahlen kleiner als 2 sind keine Primzahlen.', 'Probier alle Teiler von 2 bis n - 1. Findest du einen mit n % teiler == 0, ist n keine Primzahl.', 'Schneller: Es reicht, Teiler bis zur Wurzel von n zu prüfen (int(n ** 0.5) + 1).'],
   solution=['Gib für n < 2 sofort False zurück.', 'Prüf alle Teiler von 2 bis zur Wurzel von n.', 'Teilt einer davon n ohne Rest, gib False zurück. Sonst True.'],
   solutionCode='def is_prime(n):\n    if n < 2:\n        return False\n    for d in range(2, int(n ** 0.5) + 1):\n        if n % d == 0:\n            return False\n    return True'),
 en=dict(title='Prime numbers', description='Loops that stop early.',
   question='Write a function is_prime(n) that returns True if n is a prime number.\n\nA prime is greater than 1 and divisible only by 1 and itself.',
   starter='def is_prime(n):\n    pass\n\n\nprint([n for n in range(20) if is_prime(n)])\n',
   hints=['Numbers below 2 are not prime.', 'Try every divisor from 2 to n - 1. If n % divisor == 0 for one of them, n is not prime.', 'Faster: checking divisors up to the square root of n is enough (int(n ** 0.5) + 1).'],
   solution=['Return False right away for n < 2.', 'Check all divisors from 2 up to the square root of n.', 'If one divides n without remainder, return False. Otherwise True.'],
   solutionCode='def is_prime(n):\n    if n < 2:\n        return False\n    for d in range(2, int(n ** 0.5) + 1):\n        if n % d == 0:\n            return False\n    return True'))

ex('py-calculator-app', 'python', 'hard', 'python', dict(inputs=['3 + 4', '10 / 4', '7 / 0', 'q']),
 de=dict(title='Taschenrechner-Programm', description='Ein komplettes kleines Programm: Schleife, Eingaben zerlegen, Fehler abfangen.',
   question='Schreib ein Programm, das immer wieder eine Rechnung einliest, zum Beispiel „3 + 4“, und das Ergebnis ausgibt.\n\n• Zahl, Rechenzeichen und Zahl sind durch Leerzeichen getrennt. Die Zahlen sind ganze Zahlen.\n• Erlaubt sind + - * /\n• Bei Division durch 0 gibst du „Fehler: Division durch 0“ aus.\n• Bei der Eingabe „q“ gibst du „Tschüss!“ aus und beendest das Programm.\n\nBeispiel: 3 + 4 → 7, 10 / 4 → 2.5',
   starter='while True:\n    line = input("> ")\n    if line == "q":\n        print("Tschüss!")\n        break\n    # zerlege line in a, op und b und rechne\n',
   tests=[T('3 + 4, dann q', inputs=['3 + 4', 'q'], stdout='7\nTschüss!'),
     T('Alle Rechenarten', inputs=['2 * 6', '9 - 12', '10 / 4', 'q'], stdout='12\n-3\n2.5\nTschüss!'),
     T('Division durch 0', inputs=['7 / 0', '1 + 1', 'q'], stdout='Fehler: Division durch 0\n2\nTschüss!')],
   hints=['line.split() macht aus „3 + 4“ die Liste ["3", "+", "4"].', 'Mit a, op, b = line.split() bekommst du alle drei Teile auf einmal. Wandle a und b mit int() in Zahlen um.', 'Du kannst die Funktion calculate aus der Übung „Taschenrechner“ wiederverwenden.'],
   solution=['Eine while-True-Schleife liest Zeile für Zeile.', 'Bei „q“ verabschiedest du dich und beendest die Schleife mit break.', 'Sonst zerlegst du die Zeile, wandelst die Zahlen um und rechnest.', 'Bei Division durch 0 gibst du die Fehlermeldung aus.'],
   solutionCode='while True:\n    line = input("> ")\n    if line == "q":\n        print("Tschüss!")\n        break\n    a, op, b = line.split()\n    a, b = int(a), int(b)\n    if op == "+":\n        print(a + b)\n    elif op == "-":\n        print(a - b)\n    elif op == "*":\n        print(a * b)\n    elif op == "/":\n        if b == 0:\n            print("Fehler: Division durch 0")\n        else:\n            print(a / b)'),
 en=dict(title='Calculator program', description='A complete small program: loop, split input, handle errors.',
   question='Write a program that keeps reading a calculation such as "3 + 4" and prints the result.\n\n• Number, operator and number are separated by spaces. The numbers are integers.\n• Allowed operators: + - * /\n• For a division by 0 print "Error: division by zero".\n• On the input "q" print "Bye!" and end the program.\n\nExample: 3 + 4 → 7, 10 / 4 → 2.5',
   starter='while True:\n    line = input("> ")\n    if line == "q":\n        print("Bye!")\n        break\n    # split line into a, op and b and calculate\n',
   tests=[T('3 + 4, then q', inputs=['3 + 4', 'q'], stdout='7\nBye!'),
     T('All operators', inputs=['2 * 6', '9 - 12', '10 / 4', 'q'], stdout='12\n-3\n2.5\nBye!'),
     T('Division by zero', inputs=['7 / 0', '1 + 1', 'q'], stdout='Error: division by zero\n2\nBye!')],
   hints=['line.split() turns "3 + 4" into ["3", "+", "4"].', 'a, op, b = line.split() gets all three parts at once. Convert a and b with int().', 'You can reuse calculate from the "Calculator" exercise.'],
   solution=['A while True loop reads line by line.', 'On "q" say goodbye and leave the loop with break.', 'Otherwise split the line, convert the numbers and calculate.', 'For division by 0 print the error message.'],
   solutionCode='while True:\n    line = input("> ")\n    if line == "q":\n        print("Bye!")\n        break\n    a, op, b = line.split()\n    a, b = int(a), int(b)\n    if op == "+":\n        print(a + b)\n    elif op == "-":\n        print(a - b)\n    elif op == "*":\n        print(a * b)\n    elif op == "/":\n        if b == 0:\n            print("Error: division by zero")\n        else:\n            print(a / b)'))

# ---------------------------------------------------------------- Terminal
def task(label_de, label_en, check): return (label_de, label_en, check)
def term(id, diff, files, tasks, de, en, dirs=None, cwd='~'):
    shared = dict(files=files, dirs=dirs or [], cwd=cwd)
    de = dict(de, tasks=[dict(label=a, check=c) for a, _, c in tasks])
    en = dict(en, tasks=[dict(label=b, check=c) for _, b, c in tasks])
    ex(id, 'linux', diff, 'terminal', shared, de, en)

term('term-orient', 'easy',
 {'~/willkommen.txt': 'Willkommen auf deinem Server!\nWelcome to your server!\n', '~/notizen/einkauf.txt': 'Milch\nBrot\n'},
 [task('Finde mit pwd heraus, in welchem Ordner du bist.', 'Find out which directory you are in with pwd.', {'type': 'ran', 'cmd': 'pwd'}),
  task('Zeig mit ls an, welche Dateien es hier gibt.', 'List the files here with ls.', {'type': 'ran', 'cmd': 'ls'}),
  task('Lies die Datei willkommen.txt mit cat.', 'Read the file willkommen.txt with cat.', {'type': 'ran', 'cmd': 'cat'}),
  task('Wechsle mit cd in den Ordner notizen.', 'Change into the directory notizen with cd.', {'type': 'cwd', 'path': '~/notizen'})],
 de=dict(title='Erste Schritte im Terminal', description='Die wichtigsten Befehle, um dich auf einem Server zurechtzufinden.',
   question='Du bist per SSH auf einem Linux-Server eingeloggt. Schau dich um: Wo bist du, was liegt hier, und was steht in den Dateien?',
   hints=['Tippe einen Befehl und drück Enter. help zeigt alle Befehle.', 'cd notizen wechselt in den Ordner, cd .. geht einen Ordner zurück.'],
   solution=['pwd zeigt den aktuellen Ordner.', 'ls listet Dateien und Ordner auf.', 'cat willkommen.txt zeigt den Inhalt.', 'cd notizen wechselt in den Ordner.'],
   solutionCode='pwd\nls\ncat willkommen.txt\ncd notizen'),
 en=dict(title='First steps in the terminal', description='The key commands for finding your way around a server.',
   question='You are logged in to a Linux server via SSH. Look around: where are you, what is here, and what do the files say?',
   hints=['Type a command and press Enter. help lists all commands.', 'cd notizen enters the directory, cd .. goes back up.'],
   solution=['pwd shows the current directory.', 'ls lists files and directories.', 'cat willkommen.txt shows the content.', 'cd notizen changes into the directory.'],
   solutionCode='pwd\nls\ncat willkommen.txt\ncd notizen'))

term('term-project', 'easy', {},
 [task('Leg im Home-Ordner einen Ordner projekt an.', 'Create a directory projekt in your home directory.', {'type': 'dir', 'path': '~/projekt'}),
  task('Leg darin eine leere Datei README.md an.', 'Create an empty file README.md inside it.', {'type': 'exists', 'path': '~/projekt/README.md'}),
  task('Leg darin einen Unterordner src an.', 'Create a subdirectory src inside it.', {'type': 'dir', 'path': '~/projekt/src'}),
  task('Wechsle in den Ordner projekt/src.', 'Change into projekt/src.', {'type': 'cwd', 'path': '~/projekt/src'})],
 de=dict(title='Projektordner anlegen', description='Ordner und Dateien erstellen, wie beim Einrichten eines neuen Projekts.',
   question='Richte die Ordnerstruktur für ein neues Projekt ein:\n\n~/projekt/\n├── README.md\n└── src/',
   hints=['mkdir name legt einen Ordner an, touch name eine leere Datei.', 'Du kannst Pfade angeben: touch projekt/README.md', 'Mit tree siehst du die Struktur.'],
   solution=['mkdir projekt', 'touch projekt/README.md', 'mkdir projekt/src', 'cd projekt/src'],
   solutionCode='mkdir projekt\ntouch projekt/README.md\nmkdir projekt/src\ncd projekt/src'),
 en=dict(title='Create a project folder', description='Create directories and files, like when setting up a new project.',
   question='Set up the folder structure for a new project:\n\n~/projekt/\n├── README.md\n└── src/',
   hints=['mkdir name creates a directory, touch name an empty file.', 'You can use paths: touch projekt/README.md', 'tree shows the structure.'],
   solution=['mkdir projekt', 'touch projekt/README.md', 'mkdir projekt/src', 'cd projekt/src'],
   solutionCode='mkdir projekt\ntouch projekt/README.md\nmkdir projekt/src\ncd projekt/src'))

term('term-write', 'medium', {'~/projekt/README.md': ''},
 [task('Schreib mit echo den Text „Mein Server“ in die Datei ~/projekt/README.md.', 'Use echo to write the text "Mein Server" into ~/projekt/README.md.',
       {'type': 'content', 'path': '~/projekt/README.md', 'contains': ['Mein Server']}),
  task('Häng eine zweite Zeile „Version 1“ an, ohne die erste zu löschen.', 'Append a second line "Version 1" without deleting the first.',
       {'type': 'content', 'path': '~/projekt/README.md', 'contains': ['Mein Server\n', 'Version 1']}),
  task('Prüf das Ergebnis mit cat.', 'Check the result with cat.', {'type': 'ran', 'cmd': 'cat'})],
 de=dict(title='In Dateien schreiben', description='Ausgaben in Dateien umleiten mit > und >>.',
   question='Auf Servern gibt es keinen Texteditor mit Maus. Kleine Dateien beschreibt man oft direkt mit echo und einer Umleitung.\n\n>  überschreibt die Datei\n>> hängt am Ende an',
   hints=['echo "Mein Server" > projekt/README.md', 'Für die zweite Zeile brauchst du >> statt >.'],
   solution=['echo "Mein Server" > projekt/README.md schreibt die erste Zeile.', 'echo "Version 1" >> projekt/README.md hängt eine Zeile an.', 'cat projekt/README.md zeigt beide Zeilen.'],
   solutionCode='echo "Mein Server" > projekt/README.md\necho "Version 1" >> projekt/README.md\ncat projekt/README.md'),
 en=dict(title='Write into files', description='Redirect output into files with > and >>.',
   question='Servers have no mouse-driven text editor. Small files are often written directly with echo and a redirect.\n\n>  overwrites the file\n>> appends to the end',
   hints=['echo "Mein Server" > projekt/README.md', 'For the second line use >> instead of >.'],
   solution=['echo "Mein Server" > projekt/README.md writes the first line.', 'echo "Version 1" >> projekt/README.md appends a line.', 'cat projekt/README.md shows both lines.'],
   solutionCode='echo "Mein Server" > projekt/README.md\necho "Version 1" >> projekt/README.md\ncat projekt/README.md'))

LOG = """2026-12-14 08:59:58 INFO  server started on port 8080
2026-12-14 09:00:03 INFO  GET /api/users 200
2026-12-14 09:00:07 ERROR database connection refused
2026-12-14 09:00:09 INFO  GET /api/users 200
2026-12-14 09:00:12 WARN  slow response 2300ms
2026-12-14 09:00:15 ERROR disk almost full (95%)
2026-12-14 09:00:21 INFO  POST /api/orders 201
"""
term('term-logs', 'medium', {'/var/log/app.log': LOG},
 [task('Sieh dir die Logdatei /var/log/app.log an.', 'Look at the log file /var/log/app.log.', {'type': 'ran', 'cmd': 'cat'}),
  task('Zeig mit grep nur die Zeilen, die ERROR enthalten.', 'Use grep to show only the lines containing ERROR.', {'type': 'ran', 'cmd': 'grep'}),
  task('Speichere genau diese Fehlerzeilen in ~/fehler.txt.', 'Save exactly these error lines into ~/fehler.txt.',
       {'type': 'content', 'path': '~/fehler.txt', 'contains': ['database connection refused', 'disk almost full'], 'notContains': ['INFO', 'WARN']})],
 de=dict(title='Fehler in Logs finden', description='Mit grep die wichtigen Zeilen aus einer langen Logdatei filtern.',
   question='Deine Web-App verhält sich seltsam. Finde in der Logdatei /var/log/app.log die Fehlermeldungen und speichere sie für deine Kollegin in einer eigenen Datei.',
   hints=['grep ERROR /var/log/app.log zeigt nur passende Zeilen.', 'Mit > leitest du die Ausgabe von grep in eine Datei um.'],
   solution=['cat /var/log/app.log zeigt die ganze Datei.', 'grep ERROR /var/log/app.log filtert die Fehler.', 'grep ERROR /var/log/app.log > ~/fehler.txt speichert sie.'],
   solutionCode='cat /var/log/app.log\ngrep ERROR /var/log/app.log\ngrep ERROR /var/log/app.log > ~/fehler.txt'),
 en=dict(title='Find errors in logs', description='Use grep to filter the important lines out of a long log file.',
   question='Your web app behaves strangely. Find the error messages in the log file /var/log/app.log and save them into a separate file for your colleague.',
   hints=['grep ERROR /var/log/app.log shows only matching lines.', 'With > you redirect grep\'s output into a file.'],
   solution=['cat /var/log/app.log shows the whole file.', 'grep ERROR /var/log/app.log filters the errors.', 'grep ERROR /var/log/app.log > ~/fehler.txt saves them.'],
   solutionCode='cat /var/log/app.log\ngrep ERROR /var/log/app.log\ngrep ERROR /var/log/app.log > ~/fehler.txt'))

term('term-cleanup', 'medium',
 {'~/downloads/alt.zip': 'PK...', '~/downloads/bericht_final_v2.txt': 'Quartalsbericht\n', '~/downloads/foto.png': '\x89PNG', '~/downloads/tmp/cache.bin': '0101'},
 [task('Lösch die Datei downloads/alt.zip.', 'Delete the file downloads/alt.zip.', {'type': 'absent', 'path': '~/downloads/alt.zip'}),
  task('Benenn bericht_final_v2.txt in bericht.txt um.', 'Rename bericht_final_v2.txt to bericht.txt.', {'type': 'content', 'path': '~/downloads/bericht.txt', 'contains': ['Quartalsbericht']}),
  task('Leg einen Ordner ~/bilder an und verschieb foto.png dorthin.', 'Create a directory ~/bilder and move foto.png into it.', {'type': 'exists', 'path': '~/bilder/foto.png'}),
  task('Lösch den Ordner downloads/tmp samt Inhalt.', 'Delete the directory downloads/tmp with its contents.', {'type': 'absent', 'path': '~/downloads/tmp'})],
 de=dict(title='Aufräumen', description='Dateien löschen, umbenennen und verschieben.',
   question='Dein Download-Ordner ist chaotisch. Räum ihn auf. Schau dir vorher mit ls oder tree an, was drin ist.',
   hints=['rm datei löscht eine Datei, rm -r ordner einen Ordner mit Inhalt.', 'mv alt neu benennt um. mv datei ordner/ verschiebt.', 'Vorsicht: Gelöschtes ist auf echten Servern weg. Es gibt keinen Papierkorb.'],
   solution=['rm downloads/alt.zip', 'mv downloads/bericht_final_v2.txt downloads/bericht.txt', 'mkdir bilder, dann mv downloads/foto.png bilder/', 'rm -r downloads/tmp'],
   solutionCode='rm downloads/alt.zip\nmv downloads/bericht_final_v2.txt downloads/bericht.txt\nmkdir bilder\nmv downloads/foto.png bilder/\nrm -r downloads/tmp'),
 en=dict(title='Clean up', description='Delete, rename and move files.',
   question='Your downloads folder is a mess. Clean it up. Look at it first with ls or tree.',
   hints=['rm file deletes a file, rm -r dir a directory with its contents.', 'mv old new renames. mv file dir/ moves.', 'Careful: on real servers deleted files are gone. There is no recycle bin.'],
   solution=['rm downloads/alt.zip', 'mv downloads/bericht_final_v2.txt downloads/bericht.txt', 'mkdir bilder, then mv downloads/foto.png bilder/', 'rm -r downloads/tmp'],
   solutionCode='rm downloads/alt.zip\nmv downloads/bericht_final_v2.txt downloads/bericht.txt\nmkdir bilder\nmv downloads/foto.png bilder/\nrm -r downloads/tmp'))

term('term-pipes', 'hard', {'/var/log/access.log': ''.join(f'10.0.0.{i % 4 + 1} - GET /{p} {s}\n' for i, (p, s) in enumerate([('index.html', 200), ('login', 200), ('admin', 403), ('index.html', 200), ('admin', 403), ('api/users', 200), ('admin', 403), ('favicon.ico', 404)]))},
 [task('Zähl mit wc -l, wie viele Anfragen in /var/log/access.log stehen.', 'Count with wc -l how many requests are in /var/log/access.log.', {'type': 'ran', 'cmd': 'wc'}),
  task('Zeig nur die Anfragen mit Status 403 (verboten).', 'Show only the requests with status 403 (forbidden).', {'type': 'ran', 'cmd': 'grep'}),
  task('Schreib die Anzahl der 403-Anfragen in ~/verboten.txt (nur die Zahl). Tipp: grep 403 … | wc -l', 'Write the number of 403 requests into ~/verboten.txt (just the number). Tip: grep 403 … | wc -l',
       {'type': 'content', 'path': '~/verboten.txt', 'contains': ['3'], 'notContains': ['GET']})],
 de=dict(title='Befehle verketten', description='Mit der Pipe | die Ausgabe eines Befehls an den nächsten weitergeben.',
   question='Jemand versucht immer wieder, auf /admin zuzugreifen. Untersuch das Zugriffslog /var/log/access.log.\n\nDie Pipe | gibt die Ausgabe des linken Befehls als Eingabe an den rechten weiter.',
   hints=['wc -l /var/log/access.log zählt die Zeilen.', 'grep 403 /var/log/access.log zeigt die verbotenen Anfragen.', 'grep 403 /var/log/access.log | wc -l > ~/verboten.txt'],
   solution=['wc -l zählt Zeilen.', 'grep 403 filtert die verbotenen Anfragen.', 'Die Pipe gibt das Ergebnis an wc -l weiter, > speichert die Zahl.'],
   solutionCode='wc -l /var/log/access.log\ngrep 403 /var/log/access.log\ngrep 403 /var/log/access.log | wc -l > ~/verboten.txt'),
 en=dict(title='Chain commands', description='Pass one command\'s output to the next with the pipe |.',
   question='Someone keeps trying to access /admin. Investigate the access log /var/log/access.log.\n\nThe pipe | passes the output of the left command as input to the right one.',
   hints=['wc -l /var/log/access.log counts the lines.', 'grep 403 /var/log/access.log shows the forbidden requests.', 'grep 403 /var/log/access.log | wc -l > ~/verboten.txt'],
   solution=['wc -l counts lines.', 'grep 403 filters the forbidden requests.', 'The pipe passes the result to wc -l, > saves the number.'],
   solutionCode='wc -l /var/log/access.log\ngrep 403 /var/log/access.log\ngrep 403 /var/log/access.log | wc -l > ~/verboten.txt'))
