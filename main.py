import os

ENTRY = """Pickle-Cheese Crisp (4 minutes, one pan)

Exactly 3 ingredients:
1 flour tortilla
1 handful shredded cheddar
6 dill pickle chips

1. Put the tortilla in a dry pan on medium heat. Scatter cheese over half, lay pickles on top, fold shut.
2. Cook 90 seconds a side, pressing once with a spatula, until spotted brown and the cheese pulls.
3. Rest 30 seconds. Eat over the pan. Do not add sauce; it does not need rescuing.

Crisp edges, molten salty cheese, then a cold briny crunch. The pickle cuts the grease, so the last bite tastes like the first."""



def main():
    assert 1 <= len(ENTRY) <= 600
    assert ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
