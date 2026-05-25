import random
import turtle
import math

WORLD_MIN = -100
WORLD_MAX = 100


def get_int(message, default):
    value = input(message)

    if value.strip() == "":
        return default

    try:
        return int(value)
    except:
        print("Błędna wartość. Użyto domyślnej.")
        return default


def draw_world(path, traps, camps, treasures, goal):
    screen = turtle.Screen()
    screen.title("Symulator wyprawy")

    t = turtle.Turtle()
    t.speed(0)

    # granice świata
    t.penup()
    t.goto(WORLD_MIN, WORLD_MIN)
    t.pendown()

    for _ in range(4):
        t.forward(WORLD_MAX - WORLD_MIN)
        t.left(90)

    # osie
    t.penup()
    t.goto(WORLD_MIN, 0)
    t.pendown()
    t.goto(WORLD_MAX, 0)

    t.penup()
    t.goto(0, WORLD_MIN)
    t.pendown()
    t.goto(0, WORLD_MAX)

    # pułapki
    t.penup()
    t.color("red")
    for trap in traps:
        t.goto(trap[0], trap[1])
        t.dot(10)

    # obozy
    t.color("green")
    for camp in camps:
        t.goto(camp[0], camp[1])
        t.dot(10)

    # skarby
    t.color("gold")
    for treasure in treasures:
        t.goto(treasure[0], treasure[1])
        t.dot(10)

    # cel
    t.color("blue")
    t.goto(goal[0], goal[1])
    t.dot(15)

    # trasa
    t.color("black")
    t.penup()

    first = path[0]
    t.goto(first[0], first[1])
    t.pendown()

    for point in path[1:]:
        t.goto(point[0], point[1])

    # start
    t.penup()
    t.color("purple")
    t.goto(path[0][0], path[0][1])
    t.dot(14)

    # koniec
    t.color("orange")
    t.goto(path[-1][0], path[-1][1])
    t.dot(14)

    turtle.done()


def play():
    print("\n==============================")
    print(" SYMULATOR WYPRAWY ODKRYWCY ")
    print("==============================\n")

    name = input("Podaj nazwę odkrywcy lub pojazdu: ")

    x = get_int("Podaj pozycję startową X (-100 do 100): ", 0)
    y = get_int("Podaj pozycję startową Y (-100 do 100): ", 0)

    angle = get_int("Podaj kąt startowy (0-359): ", 0)
    energy = get_int("Podaj początkową energię: ", 100)
    max_steps = get_int("Podaj limit kroków wyprawy: ", 20)

    goal_x = random.randint(-80, 80)
    goal_y = random.randint(-80, 80)

    print("\n--- PARAMETRY WYPRAWY ---")
    print("Nazwa:", name)
    print("Start:", (x, y))
    print("Kąt startowy:", angle)
    print("Energia:", energy)
    print("Granice świata:", WORLD_MIN, "do", WORLD_MAX)
    print("Cel wyprawy:", (goal_x, goal_y))
    print("Limit kroków:", max_steps)

    # elementy świata
    traps = []
    camps = []
    treasures = []

    for _ in range(5):
        traps.append((random.randint(-90, 90), random.randint(-90, 90)))

    for _ in range(4):
        camps.append((random.randint(-90, 90), random.randint(-90, 90)))

    for _ in range(4):
        treasures.append((random.randint(-90, 90), random.randint(-90, 90)))

    step = 0
    visited_events = []
    path = [(x, y)]
    end_reason = ""
    success = False

    while True:
        if energy <= 0:
            end_reason = "Brak energii"
            break

        if step >= max_steps:
            end_reason = "Przekroczono limit kroków"
            break

        distance_to_goal = math.sqrt((goal_x - x) ** 2 + (goal_y - y) ** 2)

        if distance_to_goal < 10:
            end_reason = "Dotarto do celu"
            success = True
            break

        step += 1

        print("\n====================")
        print("KROK", step)
        print("====================")

        old_x = x
        old_y = y
        old_energy = energy

        print("Pozycja przed ruchem:", (old_x, old_y))
        print("Energia przed ruchem:", old_energy)

        action = random.choice(["prosto", "lewo", "prawo"])

        if action == "lewo":
            angle -= 45
        elif action == "prawo":
            angle += 45

        move_distance = random.randint(5, 15)

        x += int(math.cos(math.radians(angle)) * move_distance)
        y += int(math.sin(math.radians(angle)) * move_distance)

        energy -= random.randint(5, 12)

        print("Akcja:", action)
        print("Ruch o", move_distance, "punktów")
        print("Nowa pozycja:", (x, y))
        print("Energia po ruchu:", energy)

        # wyjście poza świat
        if x < WORLD_MIN:
            x = WORLD_MIN
            energy -= 10
            print("Uderzono w zachodnią granicę świata! -10 energii")

        if x > WORLD_MAX:
            x = WORLD_MAX
            energy -= 10
            print("Uderzono we wschodnią granicę świata! -10 energii")

        if y < WORLD_MIN:
            y = WORLD_MIN
            energy -= 10
            print("Uderzono w południową granicę świata! -10 energii")

        if y > WORLD_MAX:
            y = WORLD_MAX
            energy -= 10
            print("Uderzono w północną granicę świata! -10 energii")

        # pułapki
        for trap in traps:
            if abs(x - trap[0]) < 10 and abs(y - trap[1]) < 10:
                print("Wpadnięto w pułapkę! -20 energii")
                energy -= 20
                visited_events.append("Pułapka")

        # obozy
        for camp in camps:
            if abs(x - camp[0]) < 10 and abs(y - camp[1]) < 10:
                print("Odnaleziono obóz odpoczynku! +15 energii")
                energy += 15
                visited_events.append("Obóz")

        # skarby
        for treasure in treasures:
            if abs(x - treasure[0]) < 10 and abs(y - treasure[1]) < 10:
                print("Znaleziono skarb! +10 punktów energii")
                energy += 10
                visited_events.append("Skarb")

        # losowe zdarzenia
        random_event = random.randint(1, 100)

        if random_event <= 20:
            print("Burza piaskowa! Odkrywca traci 15 energii")
            energy -= 15
            visited_events.append("Burza")

        elif random_event >= 90:
            print("Szczęśliwy skrót! Przemieszczono się dodatkowo")
            x += random.randint(-10, 10)
            y += random.randint(-10, 10)
            visited_events.append("Skrót")

        print("Pozycja po kroku:", (x, y))
        print("Energia końcowa kroku:", energy)

        path.append((x, y))

    # wynik
    result_points = energy + (50 if success else 0)

    print("\n===================================")
    print(" RAPORT KOŃCOWY WYPRAWY ")
    print("===================================\n")

    print("Nazwa wyprawy:", name)
    print("Pozycja końcowa:", (x, y))
    print("Liczba kroków:", step)
    print("Pozostała energia:", energy)
    print("Powód zakończenia:", end_reason)

    if success:
        print("Wynik wyprawy: SUKCES")
    elif energy > 0:
        print("Wynik wyprawy: CZĘŚCIOWY SUKCES")
    else:
        print("Wynik wyprawy: PORAŻKA")

    print("Końcowy wynik punktowy:", result_points)

    if len(visited_events) > 0:
        print("Najważniejsze zdarzenia:")
        for event in visited_events:
            print("-", event)
    else:
        print("Brak ważnych zdarzeń")

    print("\nUruchamianie wizualizacji trasy...")

    draw_world(
        path,
        traps,
        camps,
        treasures,
        (goal_x, goal_y)
    )


while True:
    play()

    again = input("\nCzy chcesz rozpocząć nową wyprawę? (t/n): ")

    if again.lower() != "t":
        print("Koniec programu.")
        break