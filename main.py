"""2 AM three ingredient snack entry, fresh build."""

TITLE = "Pickle-Cheese Crisp (4 minutes, one pan)"

INGREDIENTS = [
    "1 flour tortilla",
    "1 handful shredded cheddar",
    "6 dill pickle chips",
]

STEPS = [
    "Put the tortilla in a dry pan on medium heat. Scatter cheese over half, lay pickles on top, fold shut.",
    "Cook 90 seconds a side, pressing once with a spatula, until spotted brown and the cheese pulls.",
    "Rest 30 seconds. Eat over the pan. Do not add sauce; it does not need rescuing.",
]

CLOSING = (
    "Crisp edges, molten salty cheese, then a cold briny crunch. "
    "The pickle cuts the grease, so the last bite tastes like the first."
)


def render():
    lines = [TITLE, "", "Exactly 3 ingredients:"]
    lines.extend(INGREDIENTS)
    lines.append("")
    for number, step in enumerate(STEPS, start=1):
        lines.append(f"{number}. {step}")
    lines.append("")
    lines.append(CLOSING)
    return "\n".join(lines)


def validate(text):
    assert len(INGREDIENTS) == 3, "must be exactly 3 ingredients"
    assert all(item.strip() for item in INGREDIENTS)
    assert 200 < len(text) < 2000, len(text)
    assert text.startswith(TITLE)
    return text


def main():
    text = validate(render())
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        print(text)


if __name__ == "__main__":
    main()
