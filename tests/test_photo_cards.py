import json

from geography.countrydeck.deck import PLACE_FIELDS, CountryDeckBuilder
from geography.features.deck import FIELDS, PlacesDeckBuilder
from tests.conftest import COUNTRY_DECKS, DATA


def place(root, name: str) -> dict:
    return json.loads((root / "places" / "features" / f"{name}.json").read_text())


def test_a_place_with_an_unrecognisable_photo_gets_no_photo_card_but_keeps_the_photo_in_its_map(tmp_path):
    builder = PlacesDeckBuilder(DATA, tmp_path, tone_photos=False)
    builder.add(place(DATA, "pompeii"))
    builder.add(place(DATA, "colosseum"))
    pompeii, colosseum = (dict(zip(FIELDS, note.fields)) | {"ords": note.ords} for note in builder.deck.notes)
    assert pompeii["ords"] == [0] and pompeii["Photo"] == "" and pompeii["Map"]
    assert colosseum["ords"] == [0, 1] and colosseum["Photo"]


def test_a_country_deck_place_with_an_unrecognisable_photo_gets_a_hint_instead(tmp_path):
    meta = json.loads((COUNTRY_DECKS / "IRN" / "meta.json").read_text())
    builder = CountryDeckBuilder(meta, tmp_path, DATA, tone_photos=False)
    builder.add_place(place(COUNTRY_DECKS / "IRN", "pasargadae"), set())
    builder.add_place(place(COUNTRY_DECKS / "IRN", "persepolis"), set())
    pasargadae, persepolis = (dict(zip(PLACE_FIELDS, note.fields)) | {"ords": note.ords} for note in builder.deck.notes)
    assert pasargadae["ords"] == [0] and pasargadae["Photo"] == "" and pasargadae["Hint"] and pasargadae["Map"]
    assert persepolis["ords"] == [0, 1] and persepolis["Photo"]
