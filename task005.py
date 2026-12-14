organizer = input("Введите ваше имя: ").strip()
print(f"Здравствуйте, {organizer}! Открываем зрительское голосование")

films = ["дюна", "аватар", "матрица", "интерстеллар", "шрек"]
print("Фильмы в программе фестиваля:", ", ".join(films))

votes = {}
for film in films:
    votes[film] = 0

voters = set()
liked_by_everyone = set(films)
liked_by_someone = set()

while True:
    name = input('\nИмя зрителя (или "стоп", чтобы закончить): ').strip()
    name_key = name.lower()
    if name_key == "стоп":
        break
    if name_key in voters:
        print(f"{name}, вы уже голосовали, второй голос не засчитан")
        continue

    answer = input("Какие фильмы вам понравились (через запятую): ")
    liked = set()
    for title in answer.split(","):
        title = title.strip().lower()
        if not title:
            continue
        if title in votes:
            liked.add(title)
        else:
            print(f"Фильма «{title}» нет в программе, голос не засчитан")

    for film in liked:
        votes[film] += 1

    voters.add(name_key)
    liked_by_everyone = liked_by_everyone & liked
    liked_by_someone = liked_by_someone | liked
    print(f"Спасибо, {name}! Засчитано голосов: {len(liked)}")

print("\nИтоги голосования")
print("Проголосовало зрителей:", len(voters))
for film in films:
    print(f"{film} - {votes[film]}")

best = max(votes.values())
if best > 0:
    winners = []
    for film in films:
        if votes[film] == best:
            winners.append(film)
    title = "Победитель" if len(winners) == 1 else "Победители"
    print(f"{title}: {', '.join(winners)} ({best})")
else:
    print("Победителя нет")

everyone = []
nobody = []
not_chosen = set(films) - liked_by_someone
for film in films:
    if voters and film in liked_by_everyone:
        everyone.append(film)
    if film in not_chosen:
        nobody.append(film)

print("Понравились всем:", ", ".join(everyone) or "таких фильмов нет")
print("Не выбрал никто:", ", ".join(nobody) or "таких фильмов нет")
print(f"\nДо свидания, {organizer}!")
