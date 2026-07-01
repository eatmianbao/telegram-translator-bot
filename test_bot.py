"""Self-check for language-direction heuristics. Run: python3 test_bot.py"""
from bot import contains_myanmar_script, is_mostly_english


def test():
    # Myanmar detection
    assert contains_myanmar_script("မင်္ဂလာပါ")
    assert not contains_myanmar_script("Hello world")
    assert contains_myanmar_script("mix မင်္ဂလာ")  # any Myanmar char counts

    # English majority heuristic (Latin alpha / all alpha > 0.5)
    assert is_mostly_english("Hello world")
    assert not is_mostly_english("မင်္ဂလာပါ")
    assert not is_mostly_english("12345 !!!")  # no alpha -> False, not a crash
    assert not is_mostly_english("")           # empty -> False

    # Direction decision the handler relies on: pure Burmese -> not english
    my = "မင်္ဂလာပါ"
    assert contains_myanmar_script(my) and not is_mostly_english(my)
    en = "Good morning"
    assert is_mostly_english(en) and not contains_myanmar_script(en)
    print("all heuristic checks passed")


if __name__ == "__main__":
    test()
