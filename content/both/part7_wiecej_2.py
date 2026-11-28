# KapiPasta - Python – DWUJĘZYCZNE zadania dodatkowe (8/8/8): +2 na każdym poziomie w lekcjach działów 7–9.
# Bilingual extra tasks (+2 per level) for chapters 7–9. Helpers as in part5_poziom2i3.py.

import importlib.util, os
_s = importlib.util.spec_from_file_location('p5', os.path.join(os.path.dirname(__file__), 'part5_poziom2i3.py'))
_m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
Q, QN, F, B, C, T2, ERR = _m.Q, _m.QN, _m.F, _m.B, _m.C, _m.T2, _m.ERR

EXTRA2 = {}

# ---------------- 7. Funkcje ----------------
EXTRA2['def'] = [
 Q(1, 'def double(x):\n    return x * 2\n\nprint(double(4))', ['8', '4', 'x * 2', 'None'], ('Funkcja zwraca podwojony argument.', 'The function returns the doubled argument.')),
 F(1, ('Uzupełnij słowo, które oddaje wynik z funkcji.', 'Fill in the word that hands back the result from a function.'), 'def add(a, b):\n    ___ a + b\n\nprint(add(2, 3))', [['return']], ('return kończy funkcję i oddaje wartość.', 'return ends the function and hands back a value.'), expect='5'),
 Q(2, 'def f(x):\n    print(x)\n\nr = f(3)\nprint(r)', ['3\nNone', '3\n3', 'None', '3'], ('Funkcja bez return zwraca None.', 'A function without return returns None.')),
 B(2, 'def hello(name):\n    print("Hi", name)\n\nhello()', 3, 'hello("Kapi")', ('Funkcja wymaga argumentu name.', 'The function requires the argument name.')),
 Q(3, 'def f(n):\n    if n > 0:\n        return "plus"\n    return "minus"\n    print("end")\n\nprint(f(5), f(-1))', ['plus minus', 'plus minus end', 'plus\nminus', 'end'], ('Kod po return nigdy się nie wykona.', 'Code after return never runs.')),
 C(3, ('Napisz funkcję <code>is_prime(n)</code> zwracającą True/False. Program wczytuje n i wypisuje wynik.', 'Write a function <code>is_prime(n)</code> that returns True/False. The program reads n and prints the result.'),
   'def is_prime(n):\n    pass\n\nprint(is_prime(int(input())))\n', ['7', '1', '91', '97'], 'def is_prime(n):\n    if n < 2:\n        return False\n    d = 2\n    while d * d <= n:\n        if n % d == 0:\n            return False\n        d += 1\n    return True\n\nprint(is_prime(int(input())))', ('Sprawdzaj dzielniki do pierwiastka z n.', 'Check divisors up to the square root of n.')),
]
EXTRA2['domyslne'] = [
 Q(1, 'def hi(name="Kapi"):\n    print("Hi", name)\n\nhi()', ['Hi Kapi', 'Hi', 'Hi name', ERR], ('Gdy brak argumentu, używana jest wartość domyślna.', 'With no argument, the default value is used.')),
 F(1, ('Uzupełnij domyślny wykładnik 2.', 'Fill in a default exponent of 2.'), 'def power(x, e=___):\n    return x ** e\n\nprint(power(5))', [['2']], ('e=2 to parametr domyślny.', 'e=2 is a default parameter.'), expect='25'),
 Q(2, 'def f(a, b=2, c=3):\n    return a + b * c\n\nprint(f(1, c=10))', ['21', '7', '31', '13'], ('b = 2 (domyślne), c = 10 (nazwane): 1 + 2 · 10.', 'b = 2 (default), c = 10 (keyword): 1 + 2 · 10.')),
 B(2, 'def f(a=1, b):\n    return a + b\n\nprint(f(2, 3))', 0, 'def f(a, b=1):', ('Parametry domyślne muszą być po zwykłych.', 'Default parameters must come after the plain ones.')),
 Q(3, 'def add(x, box=[]):\n    box.append(x)\n    return box\n\nadd(1)\nprint(add(2))', ['[1, 2]', '[2]', '[1]', ERR], ('Domyślna lista jest tworzona raz i współdzielona między wywołaniami – lepiej użyć None.', 'The default list is created once and shared between calls – better use None.')),
 C(3, ('Napisz funkcję <code>stats(*nums)</code> zwracającą krotkę (min, max, średnia z 1 miejscem). Program wczytuje liczby z linii i wypisuje wynik funkcji.', 'Write a function <code>stats(*nums)</code> that returns a tuple (min, max, average rounded to 1 place). The program reads numbers from a line and prints the result.'),
   'def stats(*nums):\n    pass\n\nprint(stats(*map(int, input().split())))\n', ['3 1 2', '5', '10 -2 7 1'], 'def stats(*nums):\n    return min(nums), max(nums), round(sum(nums) / len(nums), 1)\n\nprint(stats(*map(int, input().split())))', ('*nums zbiera dowolną liczbę argumentów w krotkę.', '*nums collects any number of arguments into a tuple.')),
]
EXTRA2['zasieg'] = [
 Q(1, 'x = 1\ndef f():\n    x = 2\n\nf()\nprint(x)', ['1', '2', 'None', ERR], ('x wewnątrz funkcji to zmienna lokalna – globalne x się nie zmienia.', 'The x inside the function is local – the global x does not change.')),
 F(1, ('Uzupełnij słowo, które pozwala zmienić zmienną globalną.', 'Fill in the word that lets you change a global variable.'), 'points = 0\ndef win():\n    ___ points\n    points += 10\n\nwin()\nprint(points)', [['global']], ('global points wskazuje zmienną spoza funkcji.', 'global points refers to the variable outside the function.'), expect='10'),
 Q(2, 'x = 5\ndef f():\n    return x * 2\n\nprint(f())', ['10', '5', 'None', ERR], ('Odczyt zmiennej globalnej w funkcji jest dozwolony.', 'Reading a global variable inside a function is allowed.')),
 B(2, 'count = 0\ndef inc():\n    count += 1\n\ninc()\nprint(count)', 2, '    global count; count += 1', ('Przypisanie robi z count zmienną lokalną, której jeszcze nie ma – potrzeba global.', 'Assigning makes count a local variable that does not exist yet – global is needed.')),
 Q(3, 'def outer():\n    n = 1\n    def inner():\n        nonlocal n\n        n += 1\n    inner()\n    inner()\n    return n\n\nprint(outer())', ['3', '1', '2', ERR], ('nonlocal pozwala zmienić zmienną funkcji zewnętrznej.', 'nonlocal lets you change a variable of the enclosing function.')),
 C(3, ('Napisz funkcję <code>counter()</code>, która zwraca funkcję. Każde wywołanie zwróconej funkcji zwiększa i zwraca licznik (1, 2, 3…). Program wczytuje n i wypisuje n kolejnych wartości.', 'Write a function <code>counter()</code> that returns a function. Each call of the returned function increases and returns a counter (1, 2, 3…). The program reads n and prints n consecutive values.'),
   'def counter():\n    pass\n\nc = counter()\nfor _ in range(int(input())):\n    print(c())\n', ['3', '1'], 'def counter():\n    n = 0\n    def step():\n        nonlocal n\n        n += 1\n        return n\n    return step\n\nc = counter()\nfor _ in range(int(input())):\n    print(c())', ('Funkcja wewnętrzna z nonlocal pamięta licznik.', 'An inner function with nonlocal remembers the counter.')),
]

# ---------------- 8. Rozszerzenia ----------------
EXTRA2['moduly'] = [
 Q(1, 'import math\nprint(math.sqrt(16))', ['4.0', '4', '16', '8.0'], ('sqrt zwraca float.', 'sqrt returns a float.')),
 F(1, ('Uzupełnij nazwę modułu z liczbami losowymi.', 'Fill in the name of the module with random numbers.'), 'import ___\nx = random.randint(1, 6)\nprint(1 <= x <= 6)', [['random']], ('Moduł random losuje liczby.', 'The random module draws numbers.'), expect='True'),
 Q(2, 'import math\nprint(math.floor(-2.5), math.ceil(-2.5))', ['-3 -2', '-2 -3', '-2 -2', '-3 -3'], ('floor zaokrągla w dół, ceil w górę.', 'floor rounds down, ceil rounds up.')),
 B(2, 'import math\nprint(sqrt(9))', 1, 'print(math.sqrt(9))', ('Po import math trzeba pisać math.sqrt.', 'After import math you must write math.sqrt.')),
 Q(3, 'from math import gcd, pi\nprint(gcd(12, 18), round(pi, 3))', ['6 3.142', '6 3.14', '3 3.142', '36 3.142'], ('from … import pozwala używać nazw bez prefiksu.', 'from … import lets you use the names without a prefix.')),
 C(3, ('Wczytaj ziarno (seed) i wypisz 5 rzutów kostką <code>random.randint(1, 6)</code> w jednej linii. Użyj <code>random.seed(seed)</code>, aby wynik był powtarzalny.', 'Read a seed and print 5 die rolls <code>random.randint(1, 6)</code> on one line. Use <code>random.seed(seed)</code> so the result is repeatable.'),
   'import random\nseed = int(input())\n', ['1', '42', '2026'], 'import random\nseed = int(input())\nrandom.seed(seed)\nprint(*[random.randint(1, 6) for _ in range(5)])', ('To samo ziarno daje te same „losowe” liczby.', 'The same seed gives the same “random” numbers.')),
]
EXTRA2['try'] = [
 Q(1, 'try:\n    x = int("abc")\nexcept ValueError:\n    x = 0\nprint(x)', ['0', 'abc', ERR, 'None'], ('Błąd konwersji zostaje złapany, a x dostaje 0.', 'The conversion error is caught and x gets 0.')),
 F(1, ('Uzupełnij słowo, które łapie błąd.', 'Fill in the word that catches the error.'), 'try:\n    print(1 / 0)\n___ ZeroDivisionError:\n    print("no!")', [['except']], ('try … except łapie wyjątki.', 'try … except catches exceptions.'), expect='no!'),
 Q(2, 'try:\n    print("A")\n    1 / 0\n    print("B")\nexcept ZeroDivisionError:\n    print("C")\nfinally:\n    print("D")', ['A\nC\nD', 'A\nB\nC\nD', 'C\nD', 'A\nD'], ('Po błędzie reszta try jest pomijana; finally wykonuje się zawsze.', 'After the error the rest of try is skipped; finally always runs.')),
 Q(2, 'try:\n    n = int("5")\nexcept ValueError:\n    print("bad")\nelse:\n    print("ok", n)', ['ok 5', 'bad', 'ok 5\nbad', '5'], ('else wykonuje się, gdy w try nie było błędu.', 'else runs when there was no error in try.')),
 Q(3, 'def check(age):\n    if age < 0:\n        raise ValueError("age < 0")\n    return age\n\ntry:\n    check(-1)\nexcept ValueError as e:\n    print("Error:", e)', ['Error: age < 0', 'Error: ValueError', '-1', 'age < 0'], ('raise zgłasza własny wyjątek, a as e daje dostęp do komunikatu.', 'raise throws your own exception, and as e gives access to the message.')),
 C(3, ('Wczytuj linie, aż pojawi się <code>end</code>. Zsumuj te, które są liczbami całkowitymi, a pozostałe policz jako błędne. Wypisz <code>sum=… bad=…</code>.', 'Read lines until <code>end</code>. Sum the ones that are integers and count the rest as bad. Print <code>sum=… bad=…</code>.'),
   'line = input()\n', ['3\nx\n4\nend', 'end', '1.5\n-2\nabc\n10\nend'], 'total = bad = 0\nwhile True:\n    line = input()\n    if line == "end":\n        break\n    try:\n        total += int(line)\n    except ValueError:\n        bad += 1\nprint(f"sum={total} bad={bad}")', ('int() w try – except ValueError liczy błędne linie.', 'int() inside try – except ValueError counts the bad lines.')),
]
EXTRA2['pliki'] = [
 Q(1, 'with open("a.txt", "w") as f:\n    f.write("Kapi")\nwith open("a.txt") as f:\n    print(f.read())', ['Kapi', 'a.txt', '4', ''], ('Najpierw zapis, potem odczyt tego samego pliku.', 'First a write, then a read of the same file.')),
 F(1, ('Uzupełnij tryb otwarcia do <b>dopisywania</b> na końcu pliku.', 'Fill in the open mode for <b>appending</b> to the end of the file.'), 'open("log.txt", "w").write("A")\nwith open("log.txt", "___") as f:\n    f.write("B")\nprint(open("log.txt").read())', [['a']], ('Tryb "a" (append) dopisuje, "w" nadpisuje.', 'Mode "a" (append) adds, "w" overwrites.'), expect='AB'),
 Q(2, 'with open("n.txt", "w") as f:\n    f.write("1\\n2\\n3\\n")\nwith open("n.txt") as f:\n    print(sum(int(x) for x in f))', ['6', '123', '3', ERR], ('Iteracja po pliku daje linie; int() radzi sobie ze znakiem nowej linii.', 'Iterating a file gives lines; int() handles the newline character.')),
 B(2, 'with open("missing_file.txt") as f:\n    print(f.read())', 0, 'with open("missing_file.txt", "w+") as f:', ('Plik nie istnieje – tryb odczytu zgłasza FileNotFoundError.', 'The file does not exist – read mode raises FileNotFoundError.')),
 Q(3, 'with open("w.txt", "w") as f:\n    print("x", "y", file=f)\nprint(repr(open("w.txt").read()))', ["'x y\\n'", "'x y'", "'xy\\n'", 'None'], ('print z file= pisze do pliku, razem ze spacją i znakiem nowej linii.', 'print with file= writes to the file, including the space and the newline.')),
 C(3, ('Wczytaj n, a potem n linii tekstu. Zapisz je do pliku <code>notes.txt</code>, a następnie odczytaj plik i wypisz linie w odwrotnej kolejności, ponumerowane: <code>1. …</code>.', 'Read n, then n lines of text. Save them to <code>notes.txt</code>, then read the file back and print the lines in reverse order, numbered: <code>1. …</code>.'),
   'n = int(input())\n', ['3\nab\ncd\nef', '1\nKapi'], 'n = int(input())\nwith open("notes.txt", "w") as f:\n    for _ in range(n):\n        f.write(input() + "\\n")\nwith open("notes.txt") as f:\n    lines = f.read().splitlines()\nfor i, line in enumerate(reversed(lines), 1):\n    print(f"{i}. {line}")', ('splitlines() dzieli tekst na linie bez znaków \\n.', 'splitlines() splits the text into lines without \\n.'),
   check=("assert 'notes.txt' in __src and 'open' in __src, 'Użyj pliku notes.txt'", "assert 'notes.txt' in __src and 'open' in __src, 'Use the file notes.txt'")),
]

# ---------------- 9. Algorytmy ----------------
EXTRA2['suma'] = [
 Q(1, 'a = [4, 7, 1]\nt = 0\nfor x in a:\n    t += x\nprint(t)', ['12', '3', '7', '0'], ('4 + 7 + 1 = 12.', '4 + 7 + 1 = 12.')),
 F(1, ('Uzupełnij, aby obliczyć średnią.', 'Fill in to compute the average.'), 'a = [2, 4, 6]\nprint(sum(a) / ___(a))', [['len']], ('Średnia = suma / liczba elementów.', 'Average = sum / number of elements.'), expect='4.0'),
 Q(2, 'a = [3, 8, 2, 8]\nm = a[0]\nfor x in a:\n    if x > m:\n        m = x\nprint(m, a.index(m))', ['8 1', '8 3', '3 0', '2 2'], ('Największa to 8; index zwraca pierwsze wystąpienie.', 'The largest is 8; index returns the first occurrence.')),
 C(2, ('Wczytaj liczby z linii i wypisz najmniejszą – <b>bez</b> min() i sort().', 'Read numbers from a line and print the smallest – <b>without</b> min() or sort().'),
   'a = list(map(int, input().split()))\n', ['5 3 9', '-1 -7 0', '4'], 'a = list(map(int, input().split()))\nm = a[0]\nfor x in a:\n    if x < m:\n        m = x\nprint(m)', ('Zacznij od pierwszego elementu, nie od 0!', 'Start from the first element, not from 0!'),
   check=("assert 'min(' not in __src and 'sort' not in __src, 'Bez min() i sort()'", "assert 'min(' not in __src and 'sort' not in __src, 'No min() or sort()'")),
 Q(3, 'a = [1, 2, 3, 4, 5, 6]\nprint(sum(x for x in a if x % 2 == 0), sum(1 for x in a if x > 3))', ['12 3', '9 3', '12 15', '21 3'], ('Suma parzystych i liczba elementów większych od 3.', 'The sum of the even numbers and the count of elements greater than 3.')),
 C(3, ('Wczytaj liczby z linii i wypisz w jednej linii: min, max i ich pozycje (indeksy pierwszego wystąpienia) – wszystko w <b>jednej</b> pętli, bez min()/max().', 'Read numbers from a line and print on one line: min, max and their positions (indexes of the first occurrence) – all in <b>one</b> loop, no min()/max().'),
   'a = list(map(int, input().split()))\n', ['3 1 4 1 5', '7', '-2 9 9 -2'], 'a = list(map(int, input().split()))\nlo = hi = 0\nfor i in range(len(a)):\n    if a[i] < a[lo]:\n        lo = i\n    if a[i] > a[hi]:\n        hi = i\nprint(a[lo], a[hi], lo, hi)', ('Pamiętaj indeksy najlepszych, a nie same wartości.', 'Remember the indexes of the best values, not just the values.'),
   check=("assert 'min(' not in __src and 'max(' not in __src, 'Bez min() i max()'", "assert 'min(' not in __src and 'max(' not in __src, 'No min() or max()'")),
]
EXTRA2['szukanie'] = [
 Q(1, 'a = [5, 3, 8]\nprint(8 in a, 4 in a)', ['True False', 'False True', 'True True', '2 -1'], ('in sprawdza, czy element jest na liście.', 'in checks whether an element is in the list.')),
 F(1, ('Uzupełnij, aby funkcja zwracała -1, gdy elementu nie ma.', 'Fill in so the function returns -1 when the element is missing.'), 'def find(a, x):\n    for i in range(len(a)):\n        if a[i] == x:\n            return i\n    return ___\n\nprint(find([1, 2], 9))', [['-1']], ('Po pętli wiemy, że elementu nie znaleziono.', 'After the loop we know the element was not found.'), expect='-1'),
 Q(2, 'a = [2, 4, 6, 8, 10, 12, 14]\nlo, hi, steps = 0, len(a) - 1, 0\nwhile lo <= hi:\n    steps += 1\n    mid = (lo + hi) // 2\n    if a[mid] == 12:\n        break\n    if a[mid] < 12:\n        lo = mid + 1\n    else:\n        hi = mid - 1\nprint(mid, steps)', ['5 2', '5 6', '6 2', '5 3'], ('Wyszukiwanie binarne: najpierw mid = 3 (8), potem mid = 5 (12).', 'Binary search: first mid = 3 (8), then mid = 5 (12).')),
 C(2, ('Wczytaj liczby z linii i szukaną x. Wypisz wszystkie indeksy, pod którymi stoi x (oddzielone spacjami), albo <code>-1</code>.', 'Read numbers from a line and a value x. Print all indexes where x stands (separated by spaces), or <code>-1</code>.'),
   'a = input().split()\nx = input()\n', ['1 2 1 3\n1', '5 6\n7', '9\n9'], 'a = input().split()\nx = input()\nidx = [i for i in range(len(a)) if a[i] == x]\nprint(*idx if idx else [-1])', ('Zbierz indeksy w liście, a gdy pusta – wypisz -1.', 'Collect the indexes in a list, and print -1 if it is empty.')),
 QN(3, ('Ile porównań (najwyżej) potrzebuje wyszukiwanie binarne w posortowanej liście 1000 elementów?', 'At most how many comparisons does binary search need in a sorted list of 1000 elements?'), ['10', '1000', '500', '100'], ('2¹⁰ = 1024 ≥ 1000, więc wystarczy około 10 kroków.', '2¹⁰ = 1024 ≥ 1000, so about 10 steps are enough.')),
 C(3, ('Napisz wyszukiwanie binarne: wczytaj posortowane liczby i x, wypisz indeks x albo <code>-1</code>. Bez <code>in</code>, index() i pętli po wszystkich elementach.', 'Write a binary search: read sorted numbers and x, print the index of x or <code>-1</code>. No <code>in</code>, index() or a loop over all elements.'),
   'a = list(map(int, input().split()))\nx = int(input())\n', ['1 3 5 7 9 11\n7', '1 3 5\n4', '2\n2', '1 2 3 4 5 6 7 8\n8'], 'a = list(map(int, input().split()))\nx = int(input())\nlo, hi = 0, len(a) - 1\nans = -1\nwhile lo <= hi:\n    mid = (lo + hi) // 2\n    if a[mid] == x:\n        ans = mid\n        break\n    if a[mid] < x:\n        lo = mid + 1\n    else:\n        hi = mid - 1\nprint(ans)', ('Za każdym razem odrzucasz połowę zakresu.', 'Each time you discard half of the range.'),
   check=("assert '.index(' not in __src and ' in a' not in __src, 'Bez index() i in'", "assert '.index(' not in __src and ' in a' not in __src, 'No index() or in'")),
]
EXTRA2['babel'] = [
 Q(1, 'a = [3, 1]\nif a[0] > a[1]:\n    a[0], a[1] = a[1], a[0]\nprint(a)', ['[1, 3]', '[3, 1]', '[1, 1]', '[3, 3]'], ('Zamiana sąsiadów to podstawowy krok sortowania bąbelkowego.', 'Swapping neighbours is the basic step of bubble sort.')),
 F(1, ('Uzupełnij warunek, aby sortować <b>rosnąco</b>.', 'Fill in the condition to sort in <b>ascending</b> order.'), 'a = [4, 2, 3]\nfor i in range(len(a)):\n    for j in range(len(a) - 1):\n        if a[j] ___ a[j + 1]:\n            a[j], a[j + 1] = a[j + 1], a[j]\nprint(a)', [['>']], ('Zamieniamy, gdy lewy jest większy.', 'Swap when the left one is bigger.'), expect='[2, 3, 4]'),
 Q(2, 'a = [5, 1, 4, 2]\nfor j in range(len(a) - 1):\n    if a[j] > a[j + 1]:\n        a[j], a[j + 1] = a[j + 1], a[j]\nprint(a)', ['[1, 4, 2, 5]', '[1, 2, 4, 5]', '[1, 5, 4, 2]', '[5, 1, 4, 2]'], ('Po jednym przejściu największy element „wypływa” na koniec.', 'After one pass the largest element “bubbles” to the end.')),
 C(2, ('Posortuj bąbelkowo liczby z linii <b>malejąco</b> i wypisz je (bez sort/sorted).', 'Bubble-sort the numbers from a line in <b>descending</b> order and print them (no sort/sorted).'),
   'a = list(map(int, input().split()))\n', ['3 1 2', '5 5 1 9', '7'], 'a = list(map(int, input().split()))\nfor i in range(len(a)):\n    for j in range(len(a) - 1 - i):\n        if a[j] < a[j + 1]:\n            a[j], a[j + 1] = a[j + 1], a[j]\nprint(*a)', ('Odwróć warunek porównania.', 'Flip the comparison.'),
   check=("assert 'sort' not in __src, 'Bez sort/sorted'", "assert 'sort' not in __src, 'No sort/sorted'")),
 QN(3, ('Ile porównań wykona prosty bubble sort (n − 1 przejść po n − 1 par) dla 10 elementów?', 'How many comparisons does a simple bubble sort (n − 1 passes over n − 1 pairs) make for 10 elements?'), ['81', '10', '45', '100'], ('(n − 1)² = 9 · 9 = 81 – dlatego to algorytm O(n²).', '(n − 1)² = 9 · 9 = 81 – that is why it is an O(n²) algorithm.')),
 C(3, ('Napisz sortowanie przez wybieranie (selection sort): wczytaj liczby, w każdym kroku znajdź najmniejszy z pozostałych i zamień go z bieżącym. Wypisz wynik. Bez sort/sorted/min.', 'Write a selection sort: read numbers, in each step find the smallest of the remaining ones and swap it with the current one. Print the result. No sort/sorted/min.'),
   'a = list(map(int, input().split()))\n', ['3 1 2', '9 -1 5 0 5', '1'], 'a = list(map(int, input().split()))\nfor i in range(len(a)):\n    m = i\n    for j in range(i + 1, len(a)):\n        if a[j] < a[m]:\n            m = j\n    a[i], a[m] = a[m], a[i]\nprint(*a)', ('Pamiętaj indeks minimum i zamieniaj raz na przejście.', 'Remember the index of the minimum and swap once per pass.'),
   check=("assert 'sort' not in __src and 'min(' not in __src, 'Bez sort i min'", "assert 'sort' not in __src and 'min(' not in __src, 'No sort or min'")),
]
EXTRA2['nwd'] = [
 Q(1, 'print(12 % 5, 10 % 5)', ['2 0', '2 2', '0 2', '2.4 2'], ('Reszta 0 oznacza podzielność.', 'A remainder of 0 means divisibility.')),
 F(1, ('Uzupełnij krok algorytmu Euklidesa.', 'Fill in the step of Euclid\'s algorithm.'), 'a, b = 48, 18\nwhile b:\n    a, b = b, a ___ b\nprint(a)', [['%']], ('NWD(a, b) = NWD(b, a % b).', 'GCD(a, b) = GCD(b, a % b).'), expect='6'),
 Q(2, 'a, b = 21, 6\nprint(a * b // 18)', ['7', '42', '3', '126'], ('NWW = a · b / NWD = 126 / 18.', 'LCM = a · b / GCD = 126 / 18.'), q=('NWD(21, 6) = 3. Co wypisze program?', 'GCD(21, 6) = 3. What will the program print?')),
 C(2, ('Wczytaj n i wypisz wszystkie jego dzielniki w jednej linii (rosnąco).', 'Read n and print all its divisors on one line (ascending).'),
   'n = int(input())\n', ['12', '7', '1'], 'n = int(input())\nprint(*[d for d in range(1, n + 1) if n % d == 0])', ('d jest dzielnikiem, gdy n % d == 0.', 'd is a divisor when n % d == 0.')),
 Q(3, 'n = 30\nf = []\nd = 2\nwhile n > 1:\n    while n % d == 0:\n        f.append(d)\n        n //= d\n    d += 1\nprint(f)', ['[2, 3, 5]', '[2, 15]', '[1, 2, 3, 5]', '[2, 3, 5, 30]'], ('Rozkład na czynniki pierwsze: 30 = 2 · 3 · 5.', 'Prime factorisation: 30 = 2 · 3 · 5.')),
 C(3, ('Sito Eratostenesa: wczytaj n i wypisz wszystkie liczby pierwsze ≤ n w jednej linii.', 'Sieve of Eratosthenes: read n and print all primes ≤ n on one line.'),
   'n = int(input())\n', ['30', '2', '100'], 'n = int(input())\nis_p = [True] * (n + 1)\nis_p[0] = is_p[1] = False\nfor i in range(2, int(n ** 0.5) + 1):\n    if is_p[i]:\n        for k in range(i * i, n + 1, i):\n            is_p[k] = False\nprint(*[i for i in range(n + 1) if is_p[i]])', ('Wykreślaj wielokrotności każdej liczby pierwszej, zaczynając od i · i.', 'Cross out the multiples of each prime, starting from i · i.')),
]
EXTRA2['bledy'] = [
 B(1, 'x = 5\nprint("x =", x', 1, 'print("x =", x)', ('Brakuje nawiasu zamykającego.', 'The closing bracket is missing.'), cause=True),
 B(1, 'for i in range(3):\nprint(i)', 1, '    print(i)', ('Ciało pętli musi być wcięte.', 'The loop body must be indented.')),
 B(2, 'age = input()\nif age > 18:\n    print("adult")', 1, 'if int(age) > 18:', ('Porównujesz tekst z liczbą – zamień age na int.', 'You are comparing text with a number – convert age to int.'), inp='20'),
 B(2, 'names = ["Kapi", "Ola"]\nfor i in range(3):\n    print(names[i])', 2, '    print(names[i % 2])', ('Lista ma 2 elementy, a pętla idzie do 2 – użyj range(len(names)).', 'The list has 2 elements but the loop goes to 2 – use range(len(names)).'), cause=True),
 B(3, 'def area(w, h):\n    return w * h\n\nprint("Area: " + area(2, 3))', 3, 'print("Area: " + str(area(2, 3)))', ('Nie można skleić tekstu z liczbą – użyj str() albo f-stringa.', 'You cannot join text with a number – use str() or an f-string.')),
 B(3, 'stock = {"apple": 3}\nfor fruit in ["apple", "pear"]:\n    print(fruit, stock[fruit])', 2, '    print(fruit, stock.get(fruit, 0))', ('Klucza "pear" nie ma w słowniku – get(…, 0) zwróci 0.', 'There is no "pear" key – get(…, 0) returns 0.')),
]
EXTRA2['rekur'] = [
 Q(1, 'def f(n):\n    if n == 0:\n        return 0\n    return n + f(n - 1)\n\nprint(f(3))', ['6', '3', '0', '9'], ('3 + 2 + 1 + 0 = 6.', '3 + 2 + 1 + 0 = 6.')),
 F(1, ('Uzupełnij przypadek bazowy silni.', 'Fill in the base case of the factorial.'), 'def fact(n):\n    if n <= 1:\n        return ___\n    return n * fact(n - 1)\n\nprint(fact(5))', [['1']], ('0! = 1! = 1.', '0! = 1! = 1.'), expect='120'),
 Q(2, 'def f(s):\n    if s == "":\n        return ""\n    return f(s[1:]) + s[0]\n\nprint(f("abc"))', ['cba', 'abc', 'a', 'bca'], ('Rekurencyjne odwracanie: najpierw reszta, potem pierwsza litera.', 'Recursive reversal: the rest first, then the first letter.')),
 C(2, ('Napisz rekurencyjną funkcję <code>power(a, n)</code> (bez ** i pętli) liczącą aⁿ dla n ≥ 0. Program wczytuje a i n.', 'Write a recursive function <code>power(a, n)</code> (no ** or loops) that computes aⁿ for n ≥ 0. The program reads a and n.'),
   'def power(a, n):\n    pass\n\na = int(input())\nn = int(input())\nprint(power(a, n))\n', ['2\n10', '5\n0', '3\n4'], 'def power(a, n):\n    if n == 0:\n        return 1\n    return a * power(a, n - 1)\n\na = int(input())\nn = int(input())\nprint(power(a, n))', ('a⁰ = 1, aⁿ = a · aⁿ⁻¹.', 'a⁰ = 1, aⁿ = a · aⁿ⁻¹.'),
   check=("assert '**' not in __src and 'for' not in __src and 'while' not in __src, 'Bez ** i pętli'", "assert '**' not in __src and 'for' not in __src and 'while' not in __src, 'No ** or loops'")),
 Q(3, 'calls = 0\ndef fib(n):\n    global calls\n    calls += 1\n    return n if n < 2 else fib(n - 1) + fib(n - 2)\n\nprint(fib(5), calls)', ['5 15', '5 5', '8 15', '5 9'], ('Naiwna rekurencja Fibonacciego liczy te same wartości wiele razy – 15 wywołań dla n = 5.', 'Naive Fibonacci recursion computes the same values many times – 15 calls for n = 5.')),
 C(3, ('Napisz rekurencyjną funkcję <code>digits(n)</code> zwracającą sumę cyfr liczby n ≥ 0 (bez pętli i bez str).', 'Write a recursive function <code>digits(n)</code> that returns the sum of the digits of n ≥ 0 (no loops and no str).'),
   'def digits(n):\n    pass\n\nprint(digits(int(input())))\n', ['1234', '0', '99999'], 'def digits(n):\n    if n < 10:\n        return n\n    return n % 10 + digits(n // 10)\n\nprint(digits(int(input())))', ('Ostatnia cyfra to n % 10, resztę liczy wywołanie dla n // 10.', 'The last digit is n % 10, the rest is handled by a call with n // 10.'),
   check=("assert 'for' not in __src and 'while' not in __src and 'str(' not in __src, 'Bez pętli i str'", "assert 'for' not in __src and 'while' not in __src and 'str(' not in __src, 'No loops or str'")),
]
