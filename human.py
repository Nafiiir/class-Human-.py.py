class Human:
    def __init__(self, name, age, favorite_tacos):
        self.name = name
        self.age = age
        self.favorite_tacos = favorite_tacos
        self.mood = "neutral"

    def introduce(self):
        return f"I am {self.name}, {self.age} years old."

    def think(self):
        if self.mood == "happy":
            return "I feel good."
        elif self.mood == "angry":
            return "I am angry."
        else:
            return "I am calm."

    def eat_tacos(self, tacos):
        if set(tacos.meats) == set(self.favorite_tacos):
            self.mood = "happy"
            return "Tacos is perfect."
        else:
            self.mood = "angry"
            return "Tacos is wrong."


class Cat:
    def __init__(self, name):
        self.name = name
        self.mood = "neutral"

    def react(self, human_message):
        msg = human_message.lower()

        if "please" in msg or "love" in msg:
            self.mood = "happy"
            return "Cat is happy."
        elif "go away" in msg or "stupid" in msg:
            self.mood = "angry"
            return "Cat is angry."
        else:
            self.mood = "confused"
            return "Cat is confused."

    def get_mood(self):
        return self.mood


class Tacos:
    def __init__(self, meats):
        self.meats = meats

    def describe(self):
        return f"Tacos: {', '.join(self.meats)}"


# ======================
# INTERACTIVE PROGRAM (QUESTIONS)
# ======================

if __name__ == "__main__":
    human = Human("Hobie", 21, ["chicken", "beef", "merguez"])
    cat = Cat("Milo")

    print(human.introduce())

    while True:
        print("\nChoose an action:")
        print("1) Talk to the cat")
        print("2) Order a tacos (3 meats)")
        print("3) Human thinks")
        print("4) Show status")
        print("5) Quit")

        choice = input("Your choice: ").strip()

        if choice == "5":
            print("Bye.")
            break

        elif choice == "1":
            msg = input("What do you say to the cat? ").strip()
            if not msg:
                print("You said nothing.")
            else:
                print("Cat reacts:", cat.react(msg))

        elif choice == "2":
            meats_text = input("Enter 3 meats separated by commas: ").strip()
            meats = [m.strip() for m in meats_text.split(",") if m.strip()]

            if len(meats) != 3:
                print("3 meats required.")
            else:
                tacos = Tacos(meats)
                print(tacos.describe())
                print(human.eat_tacos(tacos))

        elif choice == "3":
            print("Human thinks:", human.think())

        elif choice == "4":
            print("Human mood:", human.mood)
            print("Cat mood:", cat.get_mood())
            print("Favorite tacos:", ", ".join(human.favorite_tacos))

        else:
            print("Invalid choice.")
