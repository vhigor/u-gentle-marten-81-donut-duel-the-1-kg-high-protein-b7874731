from pathlib import Path

TEXT = "\n".join(
    [
        "1 kg High-Protein Donuts (about 28, ~6 g protein each)",
        "Dough: 1,000 g high-protein bread flour (13% protein), 14 g instant yeast, 80 g sugar, 18 g salt, 500 ml warm milk (35°C), 3 eggs (150 g), 80 g soft butter.",
        "Mix flour, yeast, sugar, salt, milk and eggs to a shaggy dough; rest 20 min. Knead 10 min, add butter gradually, knead 5 min more until smooth. Cover and proof 60 min at 24-26°C until doubled. Roll 1.5 cm thick, cut 9 cm rings, proof 25 min. Fry in 170°C oil 60-75 seconds per side; drain on a rack.",
        "Toppings: 1) Vanilla glaze: 200 g icing sugar + 3-4 tbsp milk + 1 tsp vanilla. 2) Cinnamon sugar: 100 g sugar + 2 tsp cinnamon; toss warm.",
        "Tips: use a thermometer, keep oil at 170°C and do not crowd; proof until puffy and a fingertip dent springs back slowly; drain on a rack, glaze warm, and store airtight once cool.",
    ]
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
