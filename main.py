import os

ENTRY = """Iced Matcha Latte (1 glass)
4 g ceremonial matcha, 60 g water, 180 g cold milk, 10 g sugar, 120 g ice.
1. Sift matcha into a bowl, add 75°C water, and whisk briskly in a W motion for 20-30 seconds until smooth and frothy.
2. Stir sugar into cold milk until dissolved.
3. Fill a glass with ice, add the milk, then slowly pour matcha over a spoon's back so it layers on top. Stir to drink.
Tip: 75°C water, never boiling, keeps matcha sweet, not bitter; 4 g to 180 g milk stays bold as ice melts.
"""

def main():
    assert 1 <= len(ENTRY) <= 500 and ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(len(ENTRY))

if __name__ == "__main__":
    main()
