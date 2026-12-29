import pickle

def all_players():
    count = int(input("Количесвто футболистов: "))
    players = []
    for i in range(count):
        player = {
            "фамилия": input("Фамилия: "),
            "амплуа": input("Амплуа: "),
            "возраст": int(input("Возраст: ")),
            "игры": int(input("Количество игр: ")),
            "дата": input("Дата игры: "),
            "голы": int(input("Количество голов: ")),
        }
        players.append(player)
    return players

def playersfile(players, filename="players.bin"):
    with open(filename, "wb") as f:
        pickle.dump(players, f)
    return filename

def bestforward(filename="players.bin"):
    with open(filename, "rb") as f:
        players = pickle.load(f)
    dates = []
    for p in players:
        if p["дата"] not in dates:
            dates.append(p["дата"])
    dates.sort(reverse=True)
    last_dates = dates[:5]
    goals = {}
    for p in players:
        if p["амплуа"] == "форвард" and p["дата"] in last_dates:
            if p["фамилия"] in goals:
                goals[p["фамилия"]] += p["голы"]
            else:
                goals[p["фамилия"]] = p["голы"]
    if not goals:
        return "Форвардов нет"
    best_name = None
    best_goals = -1
    for name in goals:
        if goals[name] > best_goals:
            best_goals = goals[name]
            best_name = name
    return best_name

def main():
    players = all_players()
    filename = playersfile(players)
    print("Данные сохранены в файл")
    print("Лучший форвард:", bestforward())
main()
