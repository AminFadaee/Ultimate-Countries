import json
from unittest import mock

import geopandas as gpd
from shapely.geometry import Point

from geography.features import collect
from geography.features.collect import PlacesCollector, PlacesOptions, PlacesPaths, document
from geography.features.kinds import Kind
from geography.features.model import Feature, Photo
from geography.features.photo_overrides import load_overrides
from geography.features.spatial import CRS
from geography.features.wikidata import ItemFacts
from geography.sources import commons
from geography.sources.commons import CommonsImage, file_url

DEFAULT = "http://commons.wikimedia.org/wiki/Special:FilePath/Taj%20Mahal%2C%20Agra%2C%20India%20edit3.jpg"
CHOSEN = file_url("File:Taj Mahal at dawn.jpg")


def described(session, source, screened=True):
    return CommonsImage(f"thumb:{source}", f"page:{source}", "Author", "CC BY-SA 4.0", "https://licence")


def collector(tmp_path, overrides=None) -> PlacesCollector:
    found = PlacesCollector(PlacesPaths(tmp_path), None)
    found.photo_overrides = overrides or {}
    return found


def taj(**fields) -> Feature:
    return Feature("Q9141", "Taj Mahal", Kind.LANDMARK, gpd.GeoSeries([Point(78, 27)], crs=CRS), qid="Q9141", images=[DEFAULT], **fields)


def collect_photo(places: PlacesCollector, feature: Feature) -> list[str]:
    fetched = []
    with (mock.patch.object(commons, "describe_image", side_effect=lambda session, source, screened=True: fetched.append((source, screened)) or described(session, source)),
          mock.patch.object(commons, "download_thumbnail", return_value=b"jpeg")):
        places._add_photos([feature], {feature.key: "taj_mahal"})
    return fetched


def test_a_commons_file_name_becomes_the_url_wikidata_uses():
    assert file_url("File:Taj_Mahal,_Agra,_India edit3.jpg") == DEFAULT


def test_overrides_are_read_by_wikidata_id(tmp_path):
    path = tmp_path / "photo_overrides.json"
    path.write_text(json.dumps({"Q9141": {"place": "Taj Mahal", "file": "File:Taj Mahal at dawn.jpg"}}))
    assert load_overrides(path) == {"Q9141": CHOSEN}
    assert load_overrides(tmp_path / "missing.json") == {}


def test_a_chosen_photo_replaces_the_wikidata_one_and_skips_the_photo_screen(tmp_path):
    feature = taj()
    assert collect_photo(collector(tmp_path, {"Q9141": CHOSEN}), feature) == [(CHOSEN, False)]
    assert feature.photo.source == CHOSEN and feature.photo.page == f"page:{CHOSEN}"


def test_a_chosen_photo_already_stored_is_kept_without_fetching(tmp_path):
    places = collector(tmp_path, {"Q9141": CHOSEN})
    collect_photo(places, taj())
    saved = taj(photo=Photo("places/photos/taj_mahal.jpg", CHOSEN, "Author", "CC BY-SA 4.0", "https://licence", f"page:{CHOSEN}"))
    places.paths.features.mkdir(parents=True)
    (places.paths.features / "taj_mahal.json").write_text(json.dumps(document(saved)))
    feature = taj()
    assert collect_photo(places, feature) == []
    assert feature.photo == saved.photo


def test_removing_a_choice_brings_back_the_wikidata_photo(tmp_path):
    places = collector(tmp_path)
    (tmp_path / "places" / "photos").mkdir(parents=True)
    (tmp_path / "places" / "photos" / "taj_mahal.jpg").write_bytes(b"chosen")
    saved = taj(photo=Photo("places/photos/taj_mahal.jpg", CHOSEN, "Author", "CC BY-SA 4.0", "https://licence", f"page:{CHOSEN}"))
    places.paths.features.mkdir(parents=True)
    (places.paths.features / "taj_mahal.json").write_text(json.dumps(document(saved)))
    feature = taj()
    assert collect_photo(places, feature) == [(DEFAULT, True)]
    assert feature.photo.source == DEFAULT


def test_refreshing_photos_records_the_new_photo_redraws_its_map_and_credits_it(tmp_path):
    places = collector(tmp_path, {"Q9141": CHOSEN})
    places.paths.features.mkdir(parents=True)
    places.paths.maps.mkdir(parents=True)
    (tmp_path / "places" / "photos").mkdir(parents=True)
    (tmp_path / "places" / "photos" / "taj_mahal.jpg").write_bytes(b"default")
    old = Photo("places/photos/taj_mahal.jpg", DEFAULT, "Yann", "CC BY-SA 3.0", "https://licence", f"page:{DEFAULT}")
    (places.paths.features / "taj_mahal.json").write_text(json.dumps(document(taj(photo=old, map="places/maps/taj_mahal.png"))))
    (places.paths.maps / "taj_mahal.png").write_bytes(b"map")
    places._load_shapes = lambda: {"Q9141": taj().geometry}
    places._complete = lambda documents: None
    drawn = []
    places._draw = lambda features, slugs, options: drawn.extend((places.paths.maps / "taj_mahal.png").exists() for _ in features)
    facts = ItemFacts("Taj Mahal", 185, images=[DEFAULT])
    with (mock.patch.object(collect, "load_our_countries", return_value={}),
          mock.patch.object(collect.FeatureQueries, "facts", return_value={"Q9141": facts}),
          mock.patch.object(commons, "describe_image", side_effect=described),
          mock.patch.object(commons, "download_thumbnail", return_value=b"chosen")):
        places.redraw(PlacesOptions(maps_only=True, refresh_photos=True))
    saved = json.loads((places.paths.features / "taj_mahal.json").read_text())
    assert saved["photo"]["source"] == CHOSEN
    assert drawn == [False]
    assert (tmp_path / "places" / "photos" / "taj_mahal.jpg").read_bytes() == b"chosen"
    assert f"page:{CHOSEN}" in (tmp_path / "places" / "CREDITS.md").read_text()


def test_a_photo_downloaded_again_keeps_its_own_source_rather_than_the_first_wikidata_image(tmp_path):
    places = collector(tmp_path)
    other = file_url("File:Another view.jpg")
    saved = taj(photo=Photo("places/photos/taj_mahal.jpg", DEFAULT, "Author", "CC BY-SA 4.0", "https://licence", f"page:{DEFAULT}"))
    places.paths.features.mkdir(parents=True)
    (places.paths.features / "taj_mahal.json").write_text(json.dumps(document(saved)))
    feature = taj()
    feature.images = [other, DEFAULT]
    assert collect_photo(places, feature) == [(DEFAULT, True)]
