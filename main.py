# SPDX-License-Identifier: MIT
import os

# Golden Whipped Cream: scented body-cream class. One 50g jar:
# 35g shea butter + 12.5g jojoba + 2.5g fragrance (5%, 50 drops).
RECIPE = (
    "Golden Whipped Cream, a J'adore-inspired scented body cream "
    "for one 50g jar: melt 35g shea butter with 12.5g jojoba oil in "
    "a bowl over simmering water, chill until it turns cloudy, then "
    "whip with a hand mixer to soft peaks. Whip in 2.5g fragrance "
    "oils (5%, 50 drops) base first: musk 4, vanilla 4, cedar 2, "
    "blackberry 2; then heart: jasmine 6, lily-of-the-valley 2, "
    "tuberose 2, freesia 2, rose 6, orchid 2, plum 2, violet 2; "
    "then top last: pear 6, melon 2, magnolia 2, peach 2, mandarin "
    "2, bergamot 2. Spoon into the jar, seal, rest cool and dark 7 "
    "days; sniff-test day 3, rewhip with 2 drops jasmine if the "
    "heart feels shy. Smooth on arms and neck after a shower: pear "
    "glows, jasmine-rose blooms, musk-vanilla-cedar lingers 3-4 "
    "hours. Patch test a dab on your inner forearm, wait 24 hours, "
    "skip broken skin, wash off if it itches or reddens."
)


def main():
    # Gate: UTF-8 text of 1 to 900 characters, not only white space.
    assert 1 <= len(RECIPE) <= 900
    assert RECIPE.strip() == RECIPE
    for note in ("pear", "melon", "magnolia", "peach", "mandarin",
                 "bergamot", "jasmine", "lily-of-the-valley", "tuberose",
                 "freesia", "rose", "orchid", "plum", "violet", "musk",
                 "vanilla", "cedar", "blackberry"):
        assert note in RECIPE, note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
