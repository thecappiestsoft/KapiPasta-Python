# KapiPasta - Python – DWUJĘZYCZNE zadania dodatkowe (8/8/8): +2 na każdym poziomie w lekcjach działów 1–6.
# Bilingual extra tasks (+2 per level) for chapters 1–6. Helpers as in part5_poziom2i3.py.
# Po zmianach uruchom: python3 tools/build.py

import importlib.util, os
_s = importlib.util.spec_from_file_location('p5', os.path.join(os.path.dirname(__file__), 'part5_poziom2i3.py'))
_m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
Q, QN, F, B, C, T2, ERR = _m.Q, _m.QN, _m.F, _m.B, _m.C, _m.T2, _m.ERR

EXTRA2 = {}

# ---------------- 1. Start ----------------
EXTRA2['print'] = [
 Q(1, 'print("Kapi")\nprint("Pasta")', ['Kapi\nPasta', 'Kapi Pasta', 'KapiPasta', 'Pasta\nKapi'], ('Każdy print zaczyna nową linię.', 'Each print starts a new line.')),
 F(1, ('Uzupełnij, aby powstał komentarz (Python ma go pominąć).', 'Fill in to make a comment (Python must skip it).'), '___ note for humans\nprint("OK")', [['#']], ('Komentarz zaczyna się znakiem #.', 'A comment starts with #.'), expect='OK'),
 Q(2, 'print("A", end="")\nprint("B", end="")\nprint("C")', ['ABC', 'A\nB\nC', 'A B C', 'AB\nC'], ('end="" sprawia, że kolejne print piszą w tej samej linii.', 'end="" keeps the following prints on the same line.')),
 C(2, ('Wypisz w <b>jednej</b> linii, jednym print: <code>Kapi;3;True</code> (użyj sep).', 'Print on <b>one</b> line with one print: <code>Kapi;3;True</code> (use sep).'),
   'print("Kapi", 3, True)\n', [''], 'print("Kapi", 3, True, sep=";")', ('sep=";" wstawia średnik między wartości.', 'sep=";" puts a semicolon between the values.'),
   check=("assert __src.count('print') == 1, 'Jeden print'", "assert __src.count('print') == 1, 'One print'")),
 Q(3, 'print("a\\tb")\nprint(len("a\\tb"))', ['a\tb\n3', 'a\\tb\n4', 'a b\n3', 'a\tb\n4'], ('\\t to jeden znak tabulacji, więc tekst ma 3 znaki.', '\\t is one tab character, so the text has 3 characters.')),
 C(3, ('Wczytaj imię i wypisz ramkę z gwiazdek wokół <code>* imię *</code> (3 linie). Dla Kapi:<br><code>********</code><br><code>* Kapi *</code><br><code>********</code>', 'Read a name and print a star frame around <code>* name *</code> (3 lines). For Kapi:<br><code>********</code><br><code>* Kapi *</code><br><code>********</code>'),
   'name = input()\n', ['Kapi', 'Ola', 'Python'], 'name = input()\nprint("*" * (len(name) + 4))\nprint("*", name, "*")\nprint("*" * (len(name) + 4))', ('Długość ramki to długość imienia + 4.', 'The frame length is the name length + 4.')),
]
EXTRA2['fstr'] = [
 Q(1, 'name = "Kapi"\nprint(f"Hi {name}!")', ['Hi Kapi!', 'Hi {name}!', 'Hi name!', 'f"Hi Kapi!"'], ('W f-stringu {name} zamienia się na wartość zmiennej.', 'In an f-string {name} becomes the value of the variable.')),
 F(1, ('Uzupełnij literę przed cudzysłowem, aby wypisało <code>3 + 4 = 7</code>', 'Fill in the letter before the quote so it prints <code>3 + 4 = 7</code>'), 'a, b = 3, 4\nprint(___"{a} + {b} = {a + b}")', [['f', 'F']], ('Litera f włącza f-string.', 'The letter f turns on the f-string.'), expect='3 + 4 = 7'),
 Q(2, 'x = 2 / 3\nprint(f"{x:.2f}")', ['0.67', '0.66', '0.6666', '0.7'], ('.2f zaokrągla do dwóch miejsc: 0.666… → 0.67.', '.2f rounds to two places: 0.666… → 0.67.')),
 Q(2, 'w = "ab"\nprint(f"[{w:<4}]")', ['[ab  ]', '[  ab]', '[ ab ]', '[ab]'], ('< wyrównuje do lewej w polu 4 znaków.', '< left-aligns in a 4-character field.')),
 Q(3, 'p = 0.256\nprint(f"{p:.1%}")', ['25.6%', '0.3%', '26%', '0.256%'], ('Format % mnoży przez 100 i dopisuje znak procentu.', 'The % format multiplies by 100 and adds a percent sign.')),
 C(3, ('Wczytaj cenę (float) i ilość (int). Wypisz paragon: <code>3 x 2.50 = 7.50</code> (ceny z 2 miejscami).', 'Read a price (float) and a quantity (int). Print a receipt: <code>3 x 2.50 = 7.50</code> (prices with 2 places).'),
   'price = float(input())\nqty = int(input())\n', ['2.5\n3', '0.99\n10', '12\n1'], 'price = float(input())\nqty = int(input())\nprint(f"{qty} x {price:.2f} = {qty * price:.2f}")', ('Jeden f-string z formatem :.2f dla obu kwot.', 'One f-string with :.2f for both amounts.')),
]

# ---------------- 2. Dane ----------------
EXTRA2['zmienne'] = [
 Q(1, 'print(type(3.0).__name__)', ['float', 'int', 'str', 'bool'], ('Kropka dziesiętna oznacza typ float.', 'A decimal point means type float.')),
 F(1, ('Uzupełnij wartość logiczną, aby wypisało <code>True</code>', 'Fill in the boolean value so it prints <code>True</code>'), 'hungry = ___\nprint(hungry)', [['True']], ('Wartości logiczne to True i False (wielką literą).', 'Boolean values are True and False (capitalised).'), expect='True'),
 Q(2, 'a, b = 1, 2\na, b = b, a\nprint(a, b)', ['2 1', '1 2', '2 2', '1 1'], ('a, b = b, a zamienia wartości miejscami.', 'a, b = b, a swaps the values.')),
 B(2, 'name = "Kapi"\nprint(Name)', 1, 'print(name)', ('Python rozróżnia wielkość liter: name i Name to dwie różne nazwy.', 'Python is case-sensitive: name and Name are different names.')),
 Q(3, 'x = 10\nx += 5\nx //= 4\nprint(x)', ['3', '3.75', '4', '15'], ('15 // 4 = 3 (dzielenie całkowite).', '15 // 4 = 3 (floor division).')),
 C(3, ('Wczytaj liczbę sekund i wypisz ją jako <code>h:mm:ss</code>, np. 3725 → <code>1:02:05</code>.', 'Read a number of seconds and print it as <code>h:mm:ss</code>, e.g. 3725 → <code>1:02:05</code>.'),
   's = int(input())\n', ['3725', '59', '86399'], 's = int(input())\nprint(f"{s // 3600}:{s % 3600 // 60:02}:{s % 60:02}")', ('Godziny: s // 3600, minuty: s % 3600 // 60, sekundy: s % 60.', 'Hours: s // 3600, minutes: s % 3600 // 60, seconds: s % 60.')),
]
EXTRA2['input'] = [
 Q(1, 'x = input()\nprint(type(x).__name__)', ['str', 'int', 'float', 'bool'], ('input() zawsze zwraca tekst.', 'input() always returns text.'), q=('Użytkownik wpisuje 5. Co wypisze program?', 'The user types 5. What will the program print?'), inp='5'),
 F(1, ('Uzupełnij, aby dla danych 4 wypisało <code>8</code>', 'Fill in so that for input 4 it prints <code>8</code>'), 'n = ___(input())\nprint(n * 2)', [['int']], ('int() zamienia tekst "4" na liczbę 4.', 'int() turns the text "4" into the number 4.'), expect='8', inp='4'),
 Q(2, 'print(int(7.9), float(3), str(5) + "1")', ['7 3.0 51', '8 3.0 6', '7 3 51', '7.9 3.0 51'], ('int() obcina część ułamkową, float(3) to 3.0, a str("5")+"1" skleja.', 'int() cuts off the fraction, float(3) is 3.0, and str(5) + "1" joins.')),
 B(2, 'n = input()\nprint(n + 1)', 1, 'print(int(n) + 1)', ('Nie można dodać liczby do tekstu – najpierw int(n).', 'You cannot add a number to text – use int(n) first.'), inp='3'),
 Q(3, 'a, b = input().split()\nprint(int(a) * int(b))', ['12', '34', '7', ERR], ('split() dzieli "3 4" na dwa teksty, które zamieniamy na liczby.', 'split() splits "3 4" into two texts that we convert to numbers.'), q=('Użytkownik wpisuje 3 4. Co wypisze program?', 'The user types 3 4. What will the program print?'), inp='3 4'),
 C(3, ('W jednej linii są trzy liczby całkowite oddzielone spacjami. Wypisz ich sumę i średnią (1 miejsce): <code>6 2.0</code>', 'One line holds three integers separated by spaces. Print their sum and average (1 place): <code>6 2.0</code>'),
   'line = input()\n', ['1 2 3', '10 0 5', '-4 7 9'], 'a, b, c = map(int, input().split())\nt = a + b + c\nprint(t, f"{t / 3:.1f}")', ('map(int, input().split()) zamienia wszystkie części na liczby.', 'map(int, input().split()) turns every part into a number.')),
]
EXTRA2['oper'] = [
 Q(1, 'print(7 // 2, 7 % 2)', ['3 1', '3.5 1', '3 0', '4 1'], ('7 // 2 = 3 reszty 1.', '7 // 2 = 3 remainder 1.')),
 F(1, ('Uzupełnij operator potęgi, aby wypisało <code>8</code>', 'Fill in the power operator so it prints <code>8</code>'), 'print(2 ___ 3)', [['**']], ('** to potęgowanie: 2³ = 8.', '** is exponentiation: 2³ = 8.'), expect='8'),
 Q(2, 'print(2 + 3 * 2 ** 2)', ['14', '100', '20', '22'], ('Najpierw potęga (4), potem mnożenie (12), na końcu dodawanie.', 'Power first (4), then multiplication (12), then addition.')),
 Q(2, 'print(-7 // 2, -7 % 2)', ['-4 1', '-3 -1', '-3 1', '-4 -1'], ('// zaokrągla w dół (do -4), a reszta ma znak dzielnika.', '// rounds down (to -4) and the remainder takes the sign of the divisor.')),
 Q(3, 'print(0.1 + 0.2 == 0.3, round(0.1 + 0.2, 2) == 0.3)', ['False True', 'True True', 'False False', 'True False'], ('Liczby float są przybliżone; po zaokrągleniu wynik się zgadza.', 'Floats are approximate; after rounding the result matches.')),
 C(3, ('Wczytaj liczbę 3-cyfrową i wypisz sumę jej cyfr (bez zamiany na tekst – użyj // i %).', 'Read a 3-digit number and print the sum of its digits (without converting to text – use // and %).'),
   'n = int(input())\n', ['123', '909', '100'], 'n = int(input())\nprint(n // 100 + n // 10 % 10 + n % 10)', ('Setki: n // 100, dziesiątki: n // 10 % 10, jedności: n % 10.', 'Hundreds: n // 100, tens: n // 10 % 10, ones: n % 10.'),
   check=("assert 'str(' not in __src and '[' not in __src, 'Bez zamiany na tekst'", "assert 'str(' not in __src and '[' not in __src, 'No conversion to text'")),
]

# ---------------- 3. Warunki ----------------
EXTRA2['logika'] = [
 Q(1, 'print(5 != 5, 3 < 4)', ['False True', 'True True', 'False False', 'True False'], ('5 != 5 jest fałszem, 3 < 4 prawdą.', '5 != 5 is false, 3 < 4 is true.')),
 F(1, ('Uzupełnij operator równości, aby wypisało <code>True</code>', 'Fill in the equality operator so it prints <code>True</code>'), 'print(2 + 2 ___ 4)', [['==']], ('== porównuje, = przypisuje.', '== compares, = assigns.'), expect='True'),
 Q(2, 'print(not (3 > 2 and 2 > 3))', ['True', 'False', 'None', ERR], ('Nawias daje False, a not odwraca na True.', 'The bracket gives False and not flips it to True.')),
 Q(2, 'print("Kapi" < "kapi", "10" < "9")', ['True True', 'False False', 'True False', 'False True'], ('Teksty porównuje się znak po znaku: "K" < "k" i "1" < "9".', 'Strings compare character by character: "K" < "k" and "1" < "9".')),
 Q(3, 'print(0 or "" or [] or "Kapi")', ['Kapi', 'True', 'False', '0'], ('or zwraca pierwszą „prawdziwą” wartość – puste wartości są fałszywe.', 'or returns the first truthy value – empty values are falsy.')),
 C(3, ('Wczytaj rok i wypisz <code>True</code>, jeśli jest przestępny (podzielny przez 4 i nie przez 100, albo podzielny przez 400), w przeciwnym razie <code>False</code>. Jedno wyrażenie logiczne!', 'Read a year and print <code>True</code> if it is a leap year (divisible by 4 and not by 100, or divisible by 400), otherwise <code>False</code>. One boolean expression!'),
   'y = int(input())\n', ['2024', '1900', '2000', '2026'], 'y = int(input())\nprint(y % 4 == 0 and y % 100 != 0 or y % 400 == 0)', ('and wiąże mocniej niż or.', 'and binds tighter than or.'),
   check=("assert 'if' not in __src, 'Bez if – samo wyrażenie'", "assert 'if' not in __src, 'No if – just an expression'")),
]
EXTRA2['if'] = [
 Q(1, 'x = 7\nif x > 5:\n    print("big")\nelse:\n    print("small")', ['big', 'small', 'big\nsmall', '7'], ('7 > 5 – wykonuje się gałąź if.', '7 > 5 – the if branch runs.')),
 F(1, ('Uzupełnij słowo kluczowe dla „w przeciwnym razie”.', 'Fill in the keyword for “otherwise”.'), 'x = 1\nif x > 5:\n    print("A")\n___:\n    print("B")', [['else']], ('else wykonuje się, gdy warunek jest fałszywy.', 'else runs when the condition is false.'), expect='B'),
 Q(2, 'x = 15\nif x > 10:\n    print("A")\nelif x > 5:\n    print("B")\nif x > 0:\n    print("C")', ['A\nC', 'A\nB\nC', 'A', 'C'], ('elif jest pomijany, gdy if był prawdziwy, ale drugi if to osobny warunek.', 'elif is skipped when the if was true, but the second if is a separate condition.')),
 B(2, 'x = 3\nif x > 2\n    print("OK")', 1, 'if x > 2:', ('Po warunku if musi być dwukropek.', 'An if condition must end with a colon.')),
 Q(3, 'x = 0\nprint("yes" if x else "no")', ['no', 'yes', '0', ERR], ('0 jest fałszywe, więc wyrażenie warunkowe daje "no".', '0 is falsy, so the conditional expression gives "no".')),
 C(3, ('Wczytaj trzy boki (int) i wypisz rodzaj trójkąta: <code>equilateral</code>, <code>isosceles</code>, <code>scalene</code> albo <code>none</code>, gdy trójkąt nie istnieje.', 'Read three sides (int) and print the triangle type: <code>equilateral</code>, <code>isosceles</code>, <code>scalene</code> or <code>none</code> when no triangle exists.'),
   'a = int(input())\nb = int(input())\nc = int(input())\n', ['3\n3\n3', '3\n4\n3', '3\n4\n5', '1\n2\n5'],
   'a = int(input())\nb = int(input())\nc = int(input())\nif a + b <= c or a + c <= b or b + c <= a:\n    print("none")\nelif a == b == c:\n    print("equilateral")\nelif a == b or b == c or a == c:\n    print("isosceles")\nelse:\n    print("scalene")',
   ('Najpierw sprawdź warunek trójkąta, potem równości boków.', 'Check the triangle inequality first, then equal sides.')),
]

# ---------------- 4. Pętle ----------------
EXTRA2['for'] = [
 Q(1, 'for i in range(3):\n    print(i)', ['0\n1\n2', '1\n2\n3', '0\n1\n2\n3', '3'], ('range(3) to 0, 1, 2.', 'range(3) is 0, 1, 2.')),
 F(1, ('Uzupełnij, aby wypisało liczby 1, 2, 3, 4, 5', 'Fill in so it prints the numbers 1, 2, 3, 4, 5'), 'for i in range(1, ___):\n    print(i)', [['6']], ('Koniec zakresu nie jest wliczany.', 'The end of a range is not included.'), expect='1\n2\n3\n4\n5'),
 Q(2, 'print(list(range(10, 0, -3)))', ['[10, 7, 4, 1]', '[10, 7, 4]', '[9, 6, 3]', '[10, 7, 4, 1, -2]'], ('Krok -3 odlicza w dół, 0 nie jest wliczane.', 'Step -3 counts down, 0 is not included.')),
 C(2, ('Wczytaj n i wypisz iloczyn liczb od 1 do n (silnię).', 'Read n and print the product of the numbers 1 to n (the factorial).'),
   'n = int(input())\n', ['5', '1', '10'], 'n = int(input())\np = 1\nfor i in range(1, n + 1):\n    p *= i\nprint(p)', ('Zacznij od p = 1 i mnóż w pętli.', 'Start with p = 1 and multiply in the loop.')),
 Q(3, 't = 0\nfor i in range(1, 10, 2):\n    t += i\nprint(t)', ['25', '45', '20', '16'], ('1 + 3 + 5 + 7 + 9 = 25.', '1 + 3 + 5 + 7 + 9 = 25.')),
 C(3, ('Wczytaj n i wypisz n pierwszych wyrazów ciągu Fibonacciego w jednej linii, np. 6 → <code>0 1 1 2 3 5</code>.', 'Read n and print the first n Fibonacci numbers on one line, e.g. 6 → <code>0 1 1 2 3 5</code>.'),
   'n = int(input())\n', ['6', '1', '12'], 'n = int(input())\na, b = 0, 1\nout = []\nfor _ in range(n):\n    out.append(a)\n    a, b = b, a + b\nprint(*out)', ('Pamiętaj dwa ostatnie wyrazy: a, b = b, a + b.', 'Keep the last two terms: a, b = b, a + b.')),
]
EXTRA2['while'] = [
 Q(1, 'n = 3\nwhile n > 0:\n    print(n)\n    n -= 1', ['3\n2\n1', '3\n2\n1\n0', '2\n1\n0', '3'], ('Pętla działa, dopóki n > 0.', 'The loop runs while n > 0.')),
 F(1, ('Uzupełnij słowo, które natychmiast kończy pętlę.', 'Fill in the word that ends the loop immediately.'), 'i = 0\nwhile True:\n    i += 1\n    if i == 3:\n        ___\nprint(i)', [['break']], ('break wychodzi z pętli.', 'break leaves the loop.'), expect='3'),
 Q(2, 'for i in range(5):\n    if i % 2:\n        continue\n    print(i)', ['0\n2\n4', '1\n3', '0\n1\n2\n3\n4', '0'], ('continue pomija liczby nieparzyste.', 'continue skips the odd numbers.')),
 B(2, 'n = 5\nwhile n > 0\n    n -= 1\nprint(n)', 1, 'while n > 0:', ('Po warunku while też musi być dwukropek.', 'A while condition must also end with a colon.')),
 Q(3, 'n = 0\nwhile n < 10:\n    n += 3\nelse:\n    print("end", n)', ['end 12', 'end 9', 'end 10', '12'], ('else pętli wykonuje się, gdy pętla skończy się bez break; n rośnie 3, 6, 9, 12.', 'A loop else runs when the loop ends without break; n grows 3, 6, 9, 12.')),
 C(3, ('Wczytuj liczby, aż pojawi się 0. Wypisz największą z nich (bez 0) – zakładamy, że przynajmniej jedna jest.', 'Read numbers until a 0 appears. Print the largest one (not counting 0) – assume there is at least one.'),
   'x = int(input())\n', ['3\n9\n2\n0', '-5\n-2\n-8\n0', '7\n0'], 'best = None\nwhile True:\n    x = int(input())\n    if x == 0:\n        break\n    if best is None or x > best:\n        best = x\nprint(best)', ('Zapamiętaj najlepszą wartość; pierwsza liczba też może być ujemna.', 'Remember the best value; the first number may be negative too.'),
   check=("assert 'max(' not in __src, 'Bez max()'", "assert 'max(' not in __src, 'No max()'")),
]
EXTRA2['zagn'] = [
 Q(1, 'for i in range(2):\n    for j in range(2):\n        print(i, j)', ['0 0\n0 1\n1 0\n1 1', '0 0\n1 1', '0 1\n1 0', '0 0\n1 0\n0 1\n1 1'], ('Pętla wewnętrzna wykonuje się w całości przy każdym obrocie zewnętrznej.', 'The inner loop runs completely for each turn of the outer one.')),
 F(1, ('Uzupełnij, aby wypisało prostokąt 3 × 4 z gwiazdek.', 'Fill in so it prints a 3 × 4 rectangle of stars.'), 'for r in range(3):\n    print("*" * ___)', [['4']], ('Każdy wiersz to 4 gwiazdki.', 'Each row is 4 stars.'), expect='****\n****\n****'),
 Q(2, 'c = 0\nfor i in range(3):\n    for j in range(i):\n        c += 1\nprint(c)', ['3', '9', '6', '0'], ('0 + 1 + 2 = 3 obroty pętli wewnętrznej.', '0 + 1 + 2 = 3 turns of the inner loop.')),
 C(2, ('Wczytaj n i wypisz trójkąt z cyfr: w wierszu i liczby od 1 do i, np. n = 3:<br><code>1</code><br><code>1 2</code><br><code>1 2 3</code>', 'Read n and print a number triangle: row i holds 1 to i, e.g. n = 3:<br><code>1</code><br><code>1 2</code><br><code>1 2 3</code>'),
   'n = int(input())\n', ['3', '1', '5'], 'n = int(input())\nfor i in range(1, n + 1):\n    print(*range(1, i + 1))', ('print(*range(1, i + 1)) wypisze liczby oddzielone spacjami.', 'print(*range(1, i + 1)) prints the numbers separated by spaces.')),
 Q(3, 'for i in range(3):\n    for j in range(3):\n        if j == 1:\n            break\n        print(i, j)', ['0 0\n1 0\n2 0', '0 0', '0 0\n0 1\n1 0', '0 0\n1 0\n2 0\n2 1'], ('break przerywa tylko pętlę wewnętrzną.', 'break stops only the inner loop.')),
 C(3, ('Wczytaj n i wypisz tabliczkę mnożenia n × n, każda liczba wyrównana do 4 znaków (<code>f"{x:4}"</code>, łącz bez spacji).', 'Read n and print the n × n multiplication table, each number right-aligned to 4 characters (<code>f"{x:4}"</code>, joined without spaces).'),
   'n = int(input())\n', ['3', '5'], 'n = int(input())\nfor i in range(1, n + 1):\n    print("".join(f"{i * j:4}" for j in range(1, n + 1)))', ('Dwie pętle lub join w każdym wierszu.', 'Two loops or a join in each row.')),
]

# ---------------- 5. Teksty ----------------
EXTRA2['slice'] = [
 Q(1, 's = "Python"\nprint(s[0], s[-1])', ['P n', 'P o', 'y n', 'n P'], ('Indeks 0 to pierwsza litera, -1 ostatnia.', 'Index 0 is the first letter, -1 the last.')),
 F(1, ('Uzupełnij, aby wypisało pierwsze 3 litery: <code>Kap</code>', 'Fill in so it prints the first 3 letters: <code>Kap</code>'), 's = "Kapibara"\nprint(s[:___])', [['3']], ('s[:3] to znaki o indeksach 0, 1, 2.', 's[:3] is the characters with indexes 0, 1, 2.'), expect='Kap'),
 Q(2, 's = "abcdefg"\nprint(s[1:6:2])', ['bdf', 'bcdef', 'ace', 'bdfg'], ('Od indeksu 1 do 5, co drugi znak.', 'From index 1 to 5, every second character.')),
 B(2, 's = "Kapi"\nprint(s[4])', 1, 'print(s[3])', ('Ostatni indeks w 4-znakowym tekście to 3.', 'The last index of a 4-character string is 3.')),
 Q(3, 's = "Kapibara"\nprint(s[-3:], s[::-2])', ['ara aaia', 'ara arbp', 'bar aaia', 'ara aiaa'], ('s[-3:] – ostatnie trzy znaki; s[::-2] – od końca co drugi.', 's[-3:] – the last three characters; s[::-2] – from the end, every second one.')),
 C(3, ('Wczytaj słowo i wypisz je z zamienioną pierwszą i ostatnią literą (słowo ma ≥ 2 znaki). Kapi → <code>iapK</code>', 'Read a word and print it with the first and last letters swapped (the word has ≥ 2 characters). Kapi → <code>iapK</code>'),
   'w = input()\n', ['Kapi', 'ab', 'Python'], 'w = input()\nprint(w[-1] + w[1:-1] + w[0])', ('Środek to w[1:-1].', 'The middle is w[1:-1].')),
]
EXTRA2['metody'] = [
 Q(1, 'print("kapi".upper())', ['KAPI', 'Kapi', 'kapi', 'kAPI'], ('upper() zamienia na wielkie litery.', 'upper() converts to capitals.')),
 F(1, ('Uzupełnij metodę, która usuwa spacje z brzegów.', 'Fill in the method that removes spaces from both ends.'), 's = "  Kapi  "\nprint(s.___())', [['strip']], ('strip() usuwa białe znaki z początku i końca.', 'strip() removes whitespace from the start and end.'), expect='Kapi'),
 Q(2, 'print("-".join("a b c".split()))', ['a-b-c', 'a b c', '-a-b-c-', 'abc'], ('split() tworzy listę ["a", "b", "c"], join skleja ją myślnikami.', 'split() makes ["a", "b", "c"], join glues it with dashes.')),
 Q(2, 's = "banana"\nprint(s.count("a"), s.find("n"), s.replace("a", "o", 1))', ['3 2 bonana', '3 2 bonono', '2 2 bonana', '3 1 bonana'], ('count liczy wystąpienia, find zwraca pierwszy indeks, a trzeci argument replace ogranicza liczbę zamian.', 'count counts occurrences, find returns the first index, and replace\'s third argument limits the replacements.')),
 Q(3, 's = "Kapi"\ns.upper()\nprint(s)', ['Kapi', 'KAPI', 'kapi', 'None'], ('Teksty są niezmienne – upper() zwraca nowy tekst, a wynik nie został zapisany.', 'Strings are immutable – upper() returns a new string, and the result was not stored.')),
 C(3, ('Wczytaj zdanie i wypisz je jako „Title Case” bez użycia title(): każde słowo z wielkiej litery, reszta małymi.', 'Read a sentence and print it in “Title Case” without title(): each word capitalised, the rest lower case.'),
   's = input()\n', ['hello KAPI friend', 'python is fun', 'x'], 's = input()\nprint(" ".join(w[0].upper() + w[1:].lower() for w in s.split()))', ('Podziel na słowa, zmień każde i połącz spacjami.', 'Split into words, change each one and join with spaces.'),
   check=("assert 'title(' not in __src and 'capitalize(' not in __src, 'Bez title() i capitalize()'", "assert 'title(' not in __src and 'capitalize(' not in __src, 'No title() or capitalize()'")),
]
EXTRA2['znaki'] = [
 Q(1, 'for ch in "abc":\n    print(ch)', ['a\nb\nc', 'abc', 'a b c', 'c\nb\na'], ('for po tekście daje kolejne znaki.', 'A for loop over a string gives each character.')),
 F(1, ('Uzupełnij, aby wypisało liczbę znaków słowa.', 'Fill in so it prints the number of characters in the word.'), 'print(___("Kapibara"))', [['len']], ('len() zwraca długość.', 'len() returns the length.'), expect='8'),
 Q(2, 'c = 0\nfor ch in "Kapi 2026!":\n    if ch.isdigit():\n        c += 1\nprint(c)', ['4', '3', '9', '0'], ('isdigit() jest prawdziwe dla cyfr 2, 0, 2, 6.', 'isdigit() is true for the digits 2, 0, 2, 6.')),
 C(2, ('Wczytaj tekst i wypisz liczbę samogłosek (a, e, i, o, u, y – małe i wielkie).', 'Read a text and print the number of vowels (a, e, i, o, u, y – lower and upper case).'),
   's = input()\n', ['Kapibara', 'PYTHON', 'xyz'], 's = input()\nc = 0\nfor ch in s.lower():\n    if ch in "aeiouy":\n        c += 1\nprint(c)', ('ch in "aeiouy" sprawdza, czy znak jest samogłoską.', 'ch in "aeiouy" checks whether a character is a vowel.')),
 Q(3, 'print(ord("a"), chr(ord("a") + 2))', ['97 c', '97 b', '65 c', '1 c'], ('ord zwraca kod znaku, chr zamienia kod z powrotem na znak.', 'ord returns a character code, chr turns a code back into a character.')),
 C(3, ('Szyfr Cezara: wczytaj tekst z małych liter i spacji oraz przesunięcie k. Przesuń każdą literę o k w alfabecie a–z (z zawijaniem), spacje zostaw.', 'Caesar cipher: read a text of lower-case letters and spaces and a shift k. Shift each letter by k in the alphabet a–z (wrapping around), keep spaces.'),
   's = input()\nk = int(input())\n', ['abc xyz\n3', 'kapi\n1', 'hello world\n13'], 's = input()\nk = int(input())\nout = ""\nfor ch in s:\n    if ch == " ":\n        out += ch\n    else:\n        out += chr((ord(ch) - 97 + k) % 26 + 97)\nprint(out)', ('(ord(ch) - 97 + k) % 26 daje nową pozycję litery.', '(ord(ch) - 97 + k) % 26 gives the new letter position.')),
]

# ---------------- 6. Kolekcje ----------------
EXTRA2['listy'] = [
 Q(1, 'a = [3, 5, 7]\nprint(a[1], len(a))', ['5 3', '3 3', '5 2', '7 3'], ('a[1] to drugi element, len – liczba elementów.', 'a[1] is the second element, len is the number of elements.')),
 F(1, ('Uzupełnij, aby wypisało ostatni element listy.', 'Fill in so it prints the last element of the list.'), 'a = [4, 8, 15]\nprint(a[___])', [['-1', '2']], ('Indeks -1 to ostatni element.', 'Index -1 is the last element.'), expect='15'),
 Q(2, 'a = [1, 2, 3, 4, 5]\nprint(a[1:4], a[::-1][0])', ['[2, 3, 4] 5', '[2, 3, 4, 5] 5', '[1, 2, 3] 1', '[2, 3, 4] 1'], ('Wycinki działają jak w tekstach; odwrócona lista zaczyna się od 5.', 'Slices work like for strings; the reversed list starts with 5.')),
 B(2, 'a = [1, 2, 3]\nprint(a[3])', 1, 'print(a[2])', ('Lista 3-elementowa ma indeksy 0, 1, 2.', 'A 3-element list has indexes 0, 1, 2.')),
 Q(3, 'a = [1, 2]\nb = a\nb[0] = 9\nprint(a)', ['[9, 2]', '[1, 2]', '[9]', ERR], ('b = a nie kopiuje listy – obie nazwy wskazują tę samą listę.', 'b = a does not copy the list – both names point to the same list.')),
 C(3, ('Wczytaj liczby z jednej linii i wypisz drugą największą <b>różną</b> wartość (są co najmniej dwie różne).', 'Read numbers from one line and print the second largest <b>distinct</b> value (there are at least two distinct ones).'),
   'nums = input().split()\n', ['3 9 2 9 5', '1 2', '-1 -5 -3'], 'nums = sorted(set(map(int, input().split())))\nprint(nums[-2])', ('Usuń powtórki (set), posortuj i weź przedostatni.', 'Remove repeats (set), sort, and take the second-to-last.')),
]
EXTRA2['metodylist'] = [
 Q(1, 'a = [1, 2]\na.append(3)\nprint(a)', ['[1, 2, 3]', '[3, 1, 2]', '[1, 2]', '[1, 2, [3]]'], ('append dopisuje na końcu.', 'append adds at the end.')),
 F(1, ('Uzupełnij metodę, która sortuje listę rosnąco.', 'Fill in the method that sorts the list in ascending order.'), 'a = [3, 1, 2]\na.___()\nprint(a)', [['sort']], ('sort() sortuje listę w miejscu.', 'sort() sorts the list in place.'), expect='[1, 2, 3]'),
 Q(2, 'a = [5, 6, 7]\nx = a.pop(0)\na.insert(1, x)\nprint(a)', ['[6, 5, 7]', '[5, 6, 7]', '[6, 7, 5]', '[5, 7, 6]'], ('pop(0) zabiera 5, insert(1, 5) wstawia ją na indeks 1.', 'pop(0) takes 5, insert(1, 5) puts it at index 1.')),
 B(2, 'a = [1, 2, 3]\na.remove(5)\nprint(a)', 1, 'a.remove(3)', ('remove zgłasza błąd, gdy elementu nie ma na liście.', 'remove raises an error when the element is not in the list.')),
 Q(3, 'a = [3, 1, 2]\nb = a.sort()\nprint(b, sorted(a, reverse=True))', ['None [3, 2, 1]', '[1, 2, 3] [3, 2, 1]', 'None [1, 2, 3]', '[1, 2, 3] [1, 2, 3]'], ('sort() zmienia listę i zwraca None; sorted() zwraca nową listę.', 'sort() changes the list and returns None; sorted() returns a new list.')),
 C(3, ('Wczytaj słowa z jednej linii i wypisz je bez powtórzeń, w kolejności pierwszego wystąpienia.', 'Read words from one line and print them without repeats, in order of first appearance.'),
   'words = input().split()\n', ['a b a c b', 'kapi kapi', 'x y z'], 'words = input().split()\nout = []\nfor w in words:\n    if w not in out:\n        out.append(w)\nprint(*out)', ('Dopisuj słowo tylko, gdy go jeszcze nie ma (not in).', 'Add a word only when it is not there yet (not in).')),
]
EXTRA2['krotki'] = [
 Q(1, 't = (4, 5, 6)\nprint(t[0] + t[2])', ['10', '9', '11', ERR], ('4 + 6 = 10 – krotki indeksuje się jak listy.', '4 + 6 = 10 – tuples are indexed like lists.')),
 F(1, ('Uzupełnij, aby wypisało liczbę różnych elementów.', 'Fill in so it prints the number of distinct elements.'), 'print(len(___([1, 1, 2, 3, 3])))', [['set']], ('set usuwa powtórzenia.', 'set removes repeats.'), expect='3'),
 Q(2, 'a = {1, 2, 3}\nb = {2, 3, 4}\nprint(sorted(a & b), sorted(a | b))', ['[2, 3] [1, 2, 3, 4]', '[1, 4] [2, 3]', '[2, 3] [1, 2, 2, 3, 3, 4]', '[1, 2, 3, 4] [2, 3]'], ('& to część wspólna, | to suma zbiorów.', '& is the intersection, | the union.')),
 B(2, 't = (1, 2, 3)\nt[0] = 9\nprint(t)', 1, 't = (9, 2, 3)', ('Krotki są niezmienne – trzeba utworzyć nową.', 'Tuples are immutable – create a new one instead.')),
 Q(3, 'x, *rest = (1, 2, 3, 4)\nprint(x, rest)', ['1 [2, 3, 4]', '1 (2, 3, 4)', '1 2', ERR], ('*rest zbiera pozostałe wartości do listy.', '*rest collects the remaining values into a list.')),
 C(3, ('Wczytaj dwie linie słów. Wypisz posortowane słowa, które występują w obu liniach (oddzielone spacjami) albo <code>-</code>, gdy takich nie ma.', 'Read two lines of words. Print the sorted words that appear in both lines (separated by spaces), or <code>-</code> if there are none.'),
   'a = input()\nb = input()\n', ['kapi has a cat\ncat has kapi', 'a b\nc d', 'x y z\nz y x'], 'a = set(input().split())\nb = set(input().split())\ncommon = sorted(a & b)\nprint(*common if common else "-")', ('Część wspólna zbiorów: a & b.', 'The intersection of sets: a & b.')),
]
EXTRA2['slowniki'] = [
 Q(1, 'd = {"a": 1, "b": 2}\nprint(d["b"])', ['2', '1', 'b', ERR], ('Do wartości dostajemy się przez klucz.', 'Values are accessed by key.')),
 F(1, ('Uzupełnij metodę, która zwraca wartość albo domyślną 0, gdy klucza brak.', 'Fill in the method that returns the value, or a default of 0 when the key is missing.'), 'd = {"x": 5}\nprint(d.___("y", 0))', [['get']], ('get(klucz, domyślna) nie zgłasza błędu.', 'get(key, default) does not raise an error.'), expect='0'),
 Q(2, 'd = {}\nfor ch in "abca":\n    d[ch] = d.get(ch, 0) + 1\nprint(d)', ["{'a': 2, 'b': 1, 'c': 1}", "{'a': 1, 'b': 1, 'c': 1}", "{'a': 2, 'b': 1, 'c': 1, 'a': 2}", '{a: 2, b: 1, c: 1}'], ('Klasyczne liczenie wystąpień z get.', 'Classic counting with get.')),
 B(2, 'd = {"a": 1}\nprint(d["b"])', 1, 'print(d.get("b"))', ('Brak klucza "b" – użyj get albo sprawdź in.', 'There is no key "b" – use get or check with in.')),
 Q(3, 'd = {"a": 3, "b": 1, "c": 2}\nprint(max(d, key=d.get), sorted(d.values()))', ['a [1, 2, 3]', 'c [1, 2, 3]', '3 [1, 2, 3]', "a ['a', 'b', 'c']"], ('max po kluczach z key=d.get wybiera klucz o największej wartości.', 'max over the keys with key=d.get picks the key with the largest value.')),
 C(3, ('Wczytaj zdanie i wypisz słowo, które pojawia się najczęściej (przy remisie – to, które pojawiło się pierwsze) oraz liczbę wystąpień, np. <code>a 3</code>.', 'Read a sentence and print the most frequent word (on a tie – the one that appeared first) and its count, e.g. <code>a 3</code>.'),
   's = input()\n', ['a b a c a b', 'kapi likes kapi', 'x y z'], 'words = input().split()\ncnt = {}\nfor w in words:\n    cnt[w] = cnt.get(w, 0) + 1\nbest = max(cnt, key=cnt.get)\nprint(best, cnt[best])', ('Słownik zachowuje kolejność dodawania, a max zwraca pierwszy najlepszy.', 'A dict keeps insertion order, and max returns the first best one.')),
]
