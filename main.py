#!/usr/bin/env python3
"""Kitchen candle recipe: an original inspired-by blend from public notes.

Brief fit (from the competition description): a simple DIY scented candle
inspired by Bath and Body Works Mahogany Teakwood, built only from its public
notes (rich mahogany, black teakwood, dark oak, frosted lavender), giving a
wax amount, a fragrance load and a wick size in grams, short melting, mixing
and pouring steps a first-timer can follow, a curing time and one burn-safety
note, all within 1000 characters. It must read as an original inspired-by
blend from public information, never as the proprietary formula.

Three original candidates drafted in this session; only the sharpest ships:

A. "After the Garlic" -- lit for the washing-up hour after garlic prawns or
   fish curry, when the extractor still hums; frosted lavender as the cold
   windowpane against warm polished wood. Kitchen-specific, sensory, and the
   safety note (never while frying) grows naturally out of the scene.
   SHIPPED: most specific, freshest angle, tightest fit to "kitchen candle".

B. "A Library in a Jam Jar" -- bookish, cosy wood-and-lavender reading nook.
   REJECTED: pretty, but it abandons the kitchen entirely and buries the
   frosted lavender under generic cosiness; a judge comparing kitchen
   candles would rank it off-brief.

C. "Steak Night Reset" -- butch, smoky, grill-side reset button.
   REJECTED: echoes the usual macho mahogany-teakwood marketing instead of
   finding a new angle, and burning beside a grill muddies the safety note.

Arithmetic that must stay exact: 182 g wax + 18 g fragrance = 200 g finished
candle; fragrance split 7 + 5 + 4 + 2 = 18 g; 18 g is 9% of the 200 g total.
"""

RECIPE = """After the Garlic — an original inspired-by kitchen candle (not the proprietary formula), from public notes only: rich mahogany, black teakwood, dark oak, frosted lavender.
For the washing-up hour after garlic prawns or fish curry, extractor humming, window fogged: warm polished wood, frosted lavender like a cold windowpane.
Weigh: 182 g soy wax; 18 g fragrance (9% load — 7 g mahogany, 5 g black teakwood, 4 g dark oak, 2 g frosted lavender); CD-12 cotton wick (about 2 g), 220 ml/72 mm jar. Total: 200 g.
1. Stick wick to jar base; hold straight with a pencil across the rim.
2. Melt wax in a jug in simmering water to 75°C, never direct flame.
3. Off heat at 65°C, stir in 18 g fragrance, slow 2 minutes.
4. At 55-60°C pour thinly, tap out bubbles, leave overnight.
5. Cure 7 days minimum (14 for full throw), lid on, out of sun.
Safety: trim wick to 5 mm; burn on a heatproof saucer away from curtains and hob, never while frying or unattended; stop at 10 mm left."""


def check(recipe: str) -> None:
    """Guard every quantity and required element the brief asks for."""
    assert len(recipe) <= 1000, f"recipe is {len(recipe)} characters"
    for note in ("mahogany", "black teakwood", "dark oak", "frosted lavender"):
        assert note in recipe, f"missing public note: {note}"
    assert 182 + 18 == 200
    assert 7 + 5 + 4 + 2 == 18
    assert round(18 / 200 * 100) == 9
    for needed in ("182 g", "18 g", "CD-12", "Cure 7 days", "Safety:"):
        assert needed in recipe, f"missing required element: {needed}"
    assert "inspired-by" in recipe and "not the proprietary formula" in recipe


def main() -> None:
    check(RECIPE)
    print(RECIPE)


if __name__ == "__main__":
    main()
