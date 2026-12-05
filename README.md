# Ultimate Countries

An Anki deck of the world's countries, territories and best-known cities, and the pipeline that builds it.

**Get the deck:** [on AnkiWeb](https://ankiweb.net/shared/info/164142051), or download `ultimate_countries.apkg` from
the [latest release](https://github.com/AminFadaee/Ultimate-Countries/releases/latest).

**Ultimate Places**, the companion deck of continents, seas, mountains, rivers, deserts, rainforests, regions and
landmarks: [on AnkiWeb](https://ankiweb.net/shared/info/216393289), or `ultimate_places.apkg` from the same release.
See [Ultimate Places](#ultimate-places) below.

It is inspired by [Ultimate Geography](https://github.com/anki-geo/ultimate-geography), the deck that got me excited
about learning geography. Ultimate Countries covers every country and territory with a permanent population: 247 in
all, each with its flag, map and capital to learn, plus demonym, languages, currency, religion, population and
government as facts on the back of the cards, and the best-known cities on the map.

Every value comes from public sources through code. There are no hand-written overrides, so the whole dataset can be
rebuilt on any day to pick up changes (new currencies, new members of an organisation, updated population figures).

## The deck

Two note types, countries and cities, all in one deck.

### Country notes

Four question cards per country:

| Question | Answer |
|---|---|
| Capital: France | Paris |
| Capital of: Paris | France |
| the flag | France |
| the locator map | France |

The back of every card also shows facts about the country: demonym, languages, currency, religion, population, form of
government and notable cities, under a line with its region. They are there to read, not to be quizzed on.

A card is only created when its data exists, and a fact that is missing is simply left out. When two countries have a capital of the same name (Jerusalem, Victoria, Kingston), the "Capital of" card is left out, because the name alone could not tell them apart.

The maps of thirty-five small island countries and territories are framed by hand, in the list in `island_frames.py`, because a rule that helps Tuvalu would spoil Greece. Each shows a red circle around its islands. Most add a magnifier, and scattered groups get one magnifier per island group (the Caribbean Netherlands has three), each enlarging a small cluster so the islands read as shapes. Islands are drawn no smaller than a minimum size in the magnifier, so a speck such as Redonda stays a speck next to Antigua and Barbuda. Many zoom out to show a larger neighbour (India for the Maldives, Madagascar for the Comoros, Australia for Tuvalu, Tonga and Samoa).

The country maps of Melanesia, Micronesia and Polynesia also draw the Equator and the International Date Line from Natural Earth wherever they cross the map, each named next to the line where it passes closest to the country; a line with no clear spot for its name is left off. Where such a map rings its islands without a magnifier (Kiribati, Micronesia, the Marshall Islands, Tokelau, Tonga, Tuvalu), every island in view gets a ring, and rings that would overlap merge into one, so Kiritimati is ringed as well as the Gilbert Islands. `uv run geography country-maps` redraws those maps, or the countries whose codes you pass.

Tap or click a map or a photo to zoom in on that spot; drag to look around, and tap again to close. This works on every map and photo in all decks.

The back of every card in all decks ends with a row of small links that open in your browser: the Wikipedia article, a Google
Images search, a YouTube search and the place on Google Maps. The country decks add the article in the country's language
(Dutch or Persian). Searches name the country too ("Ede, Netherlands"), so they find the right place.

<p>
  <img src="docs/samples/countries-capital.webp" width="49%" alt="Capital card for France">
  <img src="docs/samples/countries-capital-of.webp" width="49%" alt="Capital of card for Paris">
  <img src="docs/samples/countries-flag.webp" width="49%" alt="Flag card for France">
  <img src="docs/samples/countries-map.webp" width="49%" alt="Map card for France">
</p>

### City notes

The best-known cities of the world, 185 of them in 100 countries, each with its own locator map. The map is drawn like
an atlas page: the country's other cities are marked and named, the capital with a star, the neighbouring countries are named around it, and the city being asked about
is only outlined and magnified. The back of the card shows the same map with that city's name added:

| Question | Answer |
|---|---|
| the city's locator map, with the country's other cities named | City and country, with the city named on the map |
| Country: Lyon | France (not asked for capitals, which the capital cards already cover) |

<p>
  <img src="docs/samples/cities-map.webp" width="49%" alt="City map card for Lyon">
  <img src="docs/samples/cities-country.webp" width="49%" alt="City country card for Lyon">
</p>

### Tags

Notes are tagged so you can filter or suspend groups of them. The tags describe groups worth choosing between, never a
single country; to study one place, search for its name.

- kind: `UC::Country`, `UC::City`
- region and subregion: `UC::Asia`, `UC::Western_Europe`
- status: `UC::Sovereign`, `UC::Territory`, `UC::Disputed`
- memberships: `UC::European_Union`, `UC::NATO`, `UC::ASEAN`, …
- cities: `UC::Capital`, and `UC::Most_visited` for those on Wikipedia's most-visited cities lists

### Everything in one deck

Ultimate Countries has no subdecks. To study one group or one kind of question at a time, create a filtered deck:

1. Tools → Create Filtered Deck
2. Search for one of these (or join several with `or`):
   - `deck:"Ultimate Countries" tag:UC::Asia` for a region, or any other tag
   - `deck:"Ultimate Countries" "note:Ultimate Countries country" card:Flag` for one kind of question (Capital, Capital of,
     Flag or Map). Keep the note type in the search, because cities have a card called Map too
   - `deck:"Ultimate Countries" tag:UC::City` for the cities
3. Build

To leave a kind of card out for good, search for it in the Browser and suspend the cards: deleted cards come back when
you import an update.

## Ultimate Places

A second deck about the world's geography beyond borders: 386 places, each drawn on a map with its real outline,
coloured by kind (snowy white for mountains, orange for deserts, blue for water, green for lowlands and so on). Tap a map
or a photo to zoom in, as in Ultimate Countries.

**Get the deck:** [on AnkiWeb](https://ankiweb.net/shared/info/216393289), or download `ultimate_places.apkg` from the
[latest release](https://github.com/AminFadaee/Ultimate-Countries/releases/latest).

### Cards

| Question | Answer |
|---|---|
| the map, with the kind of place (MOUNTAIN RANGE, DESERT…) and, when the place has one, its photo inside the magnifying circle (in the corner when the map has no magnifier) | its name, with countries, one fact, a one-sentence description from Wikipedia and, for landmarks, the city and when it was built |
| a photo (mountains, volcanoes, waterfalls, canyons, reefs, rainforests, canals and landmarks), unless the photo is too hard to recognise, as with most canals and excavated ruins; those keep their photo in the map's magnifier | its name, kind, map and the same details |

<p>
  <img src="docs/samples/places-map.webp" width="49%" alt="Map card for Mount Everest, with the Himalayas around it">
  <img src="docs/samples/places-photo.webp" width="49%" alt="Photo card for the Taj Mahal">
  <img src="docs/samples/places-river.webp" width="49%" alt="River card for the Yellow River, from the Bayan Har Mountains to the Bohai Sea">
  <img src="docs/samples/places-lake.webp" width="49%" alt="Lake card for Lake Victoria, with the rivers flowing in and out">
</p>

### Everything in one deck

Ultimate Places has no subdecks. Every note is tagged with its kind and continent, for example `UP::Volcano`,
`UP::Mountain_range`, `UP::Africa` or `UP::World_Heritage`. To study one kind at a time, create a filtered deck:

1. Tools → Create Filtered Deck
2. Search for `deck:"Ultimate Places" tag:UP::Volcano` (or any other tag, or several joined with `or`)
3. Build

To leave a kind out for good, open the Browser, search for its tag and suspend the cards.

### Kinds and sources

A place is named by the title of its English Wikipedia article, without a qualifier in brackets or after a comma
("Sagrada Família", "Christ the Redeemer", "Olympia"). A place with no English article, or whose title would clash with
another place's, keeps its Wikidata label.

| Kind | Source | Rule |
|---|---|---|
| Continents | Natural Earth | All of them |
| Oceans and seas | Marine Regions (the IHO sea areas), Natural Earth for seas IHO doesn't cover (Caspian) | Linked to Wikidata; halves and basins merge into the whole sea, and marginal seas into the sea they belong to |
| Mountain ranges, deserts, plateaus, plains, basins, valleys, deltas, wetlands, peninsulas, isthmuses | Natural Earth physical regions | Natural Earth's importance rank, plus enough Wikipedia coverage to be well known |
| Rivers, lakes, reefs | Natural Earth | Same as above. A river's map also shows its source and mouth (see below) |
| Mountains and volcanoes | Natural Earth peaks and Wikidata | Well known; volcanoes by their Wikidata type |
| Waterfalls, canyons, canals | Wikidata, with shapes from Natural Earth and OpenStreetMap | The best known of each kind |
| Rainforests | RESOLVE Ecoregions 2017 | Large continuous blocks of tropical moist forest, named after the forest or the basin or island they cover |
| Regions | Wikipedia, Natural Earth | Regions whose Wikipedia infobox lists their countries (Scandinavia, the Middle East…), drawn from those countries; Natural Earth's own outline is used where the listed countries only partly belong to the region (the Sahel) and for island groups (Melanesia, Micronesia, Polynesia). Siberia is built from the Russian provinces that Wikidata lists as its parts |
| Landmarks | Wikidata, OpenStreetMap | World Heritage sites and famous structures that are buildings, monuments or archaeological sites; living cities are left out. When Wikidata says one landmark is part of another that is also in the deck (the Great Pyramid in the Giza complex), only the more widely covered one is kept. Walls (the Great Wall, Hadrian's Wall) are drawn as lines from OpenStreetMap, joined across gaps of up to about 40 km |
| Lines | Natural Earth | The Equator, the tropics, the polar circles and the International Date Line, plus the Prime Meridian |

### River maps

A river map shows the river as a blue line with small arrows for the direction of flow, and marks where it begins, where it ends and the best-known places on the way. Every name sits on the map and no river is labelled with its own name.

- **Source.** A mountain range, plateau or pass gets ink mountains and a brown label; a glacier an icy peak; a spring a rock with water coming out; a swamp or other wetland trees or reeds; a cave, a dam, a canal, a lake or a reservoir its own picture; a city, town, commune or village a small group of buildings that matches. A source that is itself a river (the Breg and Brigach for the Danube) is drawn in grey with its name. A source with no known type is a blue dot with its name where the drawn river begins, and a name that only describes the source ("source of the Seine River") becomes its type ("Spring"). A source drawn as a picture is moved to the start of the line when it is far from it, since what the source is matters more on a card than exactly where it lies.
- **Mouth.** The sea, lake or river it flows into is named. A river that ends inland fades into dunes, ends in a desert (sand dunes with the desert's name), or runs into a drawn basin, delta or dried lake ("Aral Sea (dried)"). A delta Wikidata does not outline is drawn as a fan of channels.
- **On the way.** Waterfalls, dams, gorges and lakes with at least 100 Wikipedia language editions that lie within half a degree of the river (Victoria Falls on the Zambezi, the Aswan Dam on the Nile, the Grand Canyon on the Colorado).
- **Sources of the facts.** Wikidata gives the source, mouth, tributaries and places; when it has no source, or names an area such as a basin as the mouth, the river's English Wikipedia infobox is used instead. A source field that links something wins over a location field, and a source written as a name followed by a linked place ("Chemayungdung glacier, Manasarovar" for the Brahmaputra) is that name, typed by the words in it. In a country deck, when neither names a source, the infobox in the deck's language is read too (the Atrek's Hezar Masjed Mountains come from Persian Wikipedia, the Vechte's Darfeld from Dutch), and a source more than 100 km from the English infobox's coordinates is dropped. When Wikidata lists several mouths, the preferred one wins, then the one nearest the river's ends. The line comes from Natural Earth, or OpenStreetMap where that is clearly longer. What each river map shows is recorded in the `river` field of its file in `data/places/features`.

### Surroundings on place maps

Most place maps show what lies around the place. Rivers are thin blue lines with italic names and no flow arrows, so they
never look like a river card:

- **Lakes:** the river that flows out first, then the best-known rivers that flow in, up to four in all. The rivers stop at the
  shore and are drawn inside the magnifier too.
- **Canals:** the seas, lakes and rivers they join, named inside the water at the canal's end. A sea's name may go in a sea that
  is part of it (the Atlantic in the Caribbean for the Panama Canal); a water with no outline is named at its own point when that
  lies in open water (the Saronic Gulf), and a name that does not fit on the map goes inside the magnifier.
- **Waterfalls and canyons:** the river they lie on, with a waterfall or gorge picture inside a large magnifier marker or just
  below a small one. A waterfall with no river on Wikidata takes the nearest Natural Earth river within a few kilometres.
- **Mountains and volcanoes:** the range they belong to, shaded with a dashed edge and a name chip (the Himalayas for Everest),
  and a mountain picture on the marker. When Natural Earth has no outline for the range Wikidata names, the Natural Earth range
  around the mountain is used only if Wikidata places the named range inside it (the Mont Blanc massif is in the Alps), and a
  range outline that stops short of the mountain is left out.
- **Mountain ranges, plateaus, deserts, peninsulas and basins:** their highest point, with a mountain picture and its name
  (Mont Blanc in the Alps, Aconcagua in the Andes).
- **Peninsulas, isthmuses, islands and reefs:** the seas around them, named in the water. Waters with fewer than 20 Wikipedia
  articles are left out; when Wikidata lists none, the Natural Earth waters that touch the place are used, best known first.
- **Seas:** the seas and oceans they connect to, by their own outline. When Wikidata lists none that can be drawn, the open
  Natural Earth waters that border the sea are used instead (not lagoons or lakes). A name only goes in a part of that water
  that borders the sea on the card.
- **Deltas, basins, valleys, plains, rainforests and wetlands:** up to two rivers crossing them, drawn over the area. Deserts
  and wetlands add dune or reed pictures where there is room away from the rivers.
- **Landmarks:** the river they stand on (the Yamuna at the Taj Mahal). Their town is not shown, as it would give the answer
  away.
- **National parks:** the nearest town, found by walking up Wikidata's "located in" statements to a settlement.
- **Polders:** the lakes and seas they border.
- **Sources of the facts.** Wikidata's inflow, outflow, "connects with", mouth, source, body-of-water, mountain-range,
  highest-point and "located in" statements; lines and outlines from Natural Earth, or OpenStreetMap where Natural Earth has
  none. What each map shows is recorded in the `surroundings` field of its file. Places with nothing to show, such as a plateau
  with no highest point on Wikidata, keep a plain map. World-view maps (continents, oceans) stay plain.

Countries are computed from the shapes: the countries that hold a share of an area, border a sea or lake, contain a point or are
crossed by a line or river. A country that Wikidata names for a place is added only if it lies within 50 km of it. Continents come from the Natural Earth continent shapes, so Siberia is in Asia and Martinique in the Americas. Facts (heights, lengths, areas) come from Wikidata, converted to metric; build dates and cultures
from the Wikipedia infobox; the sentence on the back of each card from the English Wikipedia summary; photos from Wikimedia Commons, normally the place's Wikidata image, or the Commons file chosen for it in `data/photo_overrides.json` (by Wikidata id, shared by all decks; remove an entry to go back to the Wikidata image), with their author and licence recorded in `data/places/CREDITS.md`; when a deck is built, each photo gets an automatic contrast and brightness correction only if it looks flat, dark or washed out (`--plain-photos` on `places-deck` and `country-deck` leaves it out), and is fitted within 1,600 pixels as a JPEG so a deck stays under 100 MB. A place inside a disputed area is listed with its city only, not a country.

## Country decks

A deck for one country, in the same style as the other two: **Ultimate Iran Geography** and **Ultimate Netherlands
Geography** are published, and `geography country CODE` builds one for any other country. Each deck stands alone, and a
place that is also in Ultimate Places is tagged `Also_in_Places`, so you can suspend one copy if you use both.

| Note | Cards |
|---|---|
| Province | the map (province highlighted, its centre a black dot) → name; province → centre; centre → province |
| City | the map, with the other cities and the neighbouring countries named → city; city → province (not asked for provincial centres) |
| Neighbour | the map, anchored on the country → neighbour, with its capital, flag and facts on the back |
| Place | the map or the photo → name, as in Ultimate Places |

<p>
  <img src="docs/samples/netherlands-province.webp" width="49%" alt="Province card for Utrecht">
  <img src="docs/samples/netherlands-place.webp" width="49%" alt="Place card for Terschelling, with the North Sea and the Wadden Sea">
  <img src="docs/samples/iran-city.webp" width="49%" alt="City card for Isfahan">
  <img src="docs/samples/iran-river.webp" width="49%" alt="River card for the Sefid Rud">
</p>

Every name is also shown in the country's own language: the first official language on Wikidata, or the one you pass with
`--language`. Where a voice is configured for that language (Dutch and Persian), a ▶ button next to the native name speaks it;
nothing plays by itself. `uv run --extra speech geography country-audio CODE` makes the clips (Dutch with Supertonic-3, voice M1;
Persian with Piper, voice `fa_IR-ganji-medium`), named after a hash of the voice and text so an update only adds new names, and
the deck build needs no speech libraries. To add a language, add its engine and voice to `SPEECH` in `countrydeck/speech.py`. Maps share one frame per deck, so the country stays the same size on every card, and areas that Natural Earth
lists as disputed are drawn in the disputed colour.

River maps are the exception: they use the same river art as Ultimate Places (see [River maps](#river-maps)), framed on the
river itself (at least 40 km across, with the detailed coastline and lakes when the frame is that small), and the deck's
cities within 10 km of the river are named. The river's name appears only on the answer side. Each river map is measured as
it is drawn: the river must fill at least 15% of the card, the source and mouth must touch the line, flow arrows must be at
least 40 pt apart, and no label may overlap another, the river or the edge. A map that fails is logged and the river gets a
plain map instead.

What goes in is chosen by rules relative to the country, not by hand:

- **Provinces:** the first-level divisions in Natural Earth that lie on the mainland (units more than 300 km away, such as
  the Caribbean Netherlands, are left out unless you pass `--include-overseas`), with the centre, population and area from Wikidata.
- **Cities:** every provincial centre, plus cities of at least 100,000 people with 40 Wikipedia languages, or at least 60,000
  with 65. A smaller city close to a much larger one is left out unless it has 50 languages, and administrative mergers of
  several towns are not counted as cities.
- **Neighbours:** countries that touch, plus countries that share a maritime boundary within 300 km, from Marine Regions.
- **Places:** the UNESCO sites, the best-covered mountains, rivers, lakes, islands, seas, parks and similar kinds (the cut-off
  is relative to the country, because Wikipedia covers some countries far better than others), landmarks with a heritage
  designation, a few museums, stadiums, airports, ports and flood defences, and the country's highest and lowest points.
  A river is left out when Natural Earth and OpenStreetMap draw less than 40% of its length.

## How the data is chosen

| Field | Source | Rule |
|---|---|---|
| Country list | ISO 3166, restcountries | Every entity with an ISO 3166 code, plus sovereign states without one (Kosovo, Abkhazia…), keeping only places with a permanent population: listed in Wikipedia's population list, or at least 2,250 people |
| Name | Wikipedia | The title of the country's English Wikipedia article, which follows the most common English name |
| Subregion | Unicode CLDR | The UN geoscheme subregion of each country |
| Demonym, currencies, government label, capitals | restcountries | Demonym spelling cross-checked with Wikidata |
| Capital cities, notable cities, city populations | Wikidata, GeoNames | Up to five notable cities per country rank on fame (Wikipedia sitelinks) and size, skipping suburbs, villages, islands, archaeological sites and administrative divisions. Cities are named by the shorter of their Wikidata label and English Wikipedia title. They are the "Cities" chip on the cards and the labels on the city maps |
| City cards | Natural Earth populated places, Wikidata, Wikipedia | A city that Wikipedia covers in at least 180 languages, that has at least 100,000 people and that its English article read at least 25,000 times in the past year, or one on Wikipedia's most-visited cities lists (Euromonitor, Mastercard) with at least 100 languages (and the same readership). At most eight per country, ranked by fame and size; cities that are countries themselves are left out |
| Population | World Bank | Latest figure, at most 5 years old; restcountries otherwise |
| Official languages | Wikipedia, Wikidata | National and regional status from Wikipedia's list of official languages |
| Spoken languages | Unicode CLDR | Includes second-language speakers |
| State religion | Wikipedia | Current states with a state religion |
| Religious composition | Pew Research Center | 2020 figures; places under 100,000 people are not covered |
| Main currency | ISO 4217 | A real ISO currency, preferring the country's own |
| Government form | restcountries, Wikidata | Short form derived from the full label by keyword rules |
| Memberships | restcountries, Wikidata | Wikidata adds only recent joins that both sides of the membership record |
| Maps | Natural Earth, OpenStreetMap | Rendered locally. Disputed areas in Natural Earth are shaded on the map of every country that claims or administers them |

When sources disagree and no rule settles it, the field is left empty rather than guessed.

## Building it yourself

Requires Python 3.13 and [uv](https://docs.astral.sh/uv/).

```sh
uv sync
echo 'RESTCOUNTRIES_API_KEY=your-key' > .env
```

```sh
uv run geography collect      # fetch data, flags, city lists and render maps into data/
uv run geography check        # accuracy against the reference set, anomalies, card and fact coverage
uv run geography deck         # build build/ultimate_countries.apkg
uv run geography places       # collect places, photos and maps into data/places/
uv run geography places-deck  # build build/ultimate_places.apkg
uv run geography country IRN       # collect a country's provinces, cities, neighbours and places, and draw its maps
uv run geography country-deck IRN  # build build/ultimate_iran_geography.apkg
uv run geography samples      # render the sample cards in docs/samples/ from the built decks, in night mode
```

The first `collect` downloads several hundred MB of source data and renders about 620 maps, which takes a few hours.
Later runs reuse the caches.

Useful options:

- `collect --skip-maps` refreshes the data only
- `collect --refresh-cities` re-ranks notable and famous cities, which are otherwise refreshed every 30 days
- `collect --only-cities` selects the famous cities and renders their maps without refreshing any other data
- `collect --rerender-maps` redraws every map that has changed. Maps are kept in `src/geography/cache/maps` under a fingerprint of everything they are drawn from (the shapes, labels, drawing code, base data and library versions), so a map that nothing has changed is copied rather than redrawn, and an interrupted run picks up where it stopped. Delete that folder to redraw everything
- `collect --workers N` sets the number of parallel map renderers (default 4)
- `check --details` lists every failure and anomaly
- `places --rerender-maps` redraws every place map that has changed, using the same cache
- `places --maps-only` and `country IRN --maps-only` skip collecting: they reuse the saved place files and the place
  outlines kept in `src/geography/cache/place_shapes`, redo only the river and surroundings research and draw the missing
  maps (every changed one with `--rerender-maps`). Use them after changing drawing or surroundings code; they take minutes,
  where a full `places` run takes about an hour. Delete a map file to have it redrawn
- `places --photos-only` and `country IRN --photos-only` do the same after fetching every place's photo again, so a change
  to `data/photo_overrides.json` (or to a Wikidata image) reaches the photos, the credits and the maps it shows in

`place` renders a map for any single place, independent of the deck:

```sh
uv run geography place "Bruges" --country Belgium --borders regions
```

## Releasing

Releases are built by GitHub Actions from the committed data, flags and maps.

```sh
uv run geography collect
uv run geography check
uv run geography places
git add data
git commit -m "Update data"
git push
git tag v$(date +%Y.%m.%d)
git push origin v$(date +%Y.%m.%d)
```

Versions are dates, so the version says how fresh the data is. Pushing the tag builds `ultimate_countries.apkg`,
`ultimate_places.apkg` and one deck for every country in `data/country_decks`, and publishes them as a release under that tag.
The release notes are read from `docs/releases/<tag>.md`.

## Quality checks

`reference/countries.json` holds hand-checked answers for 46 countries. It is only used to measure accuracy and never
feeds into the data. `geography check` scores every field against it, scans all entries for anomalies (duplicate
languages, capitals smaller than they should be, contradictory flags) and reports how many countries have each card and fact.

### Tests

`uv run pytest` runs in about a minute without touching the network:

- **Rules:** infobox parsing, source and mouth choice, river geometry, name normalisation and the length check.
- **Recorded research:** the river facts of a dozen rivers, from Wikidata, Wikipedia and Nominatim answers stored in
  `tests/fixtures/http`. `uv run pytest --record` fetches whatever a new or changed test is missing.
- **Data:** every place has its map and answer map, names are written out and normalised, no text carries the
  Arabian Gulf alias, no length contradicts its description, and every map has the card size with its feature visible.
- **Decks:** run with `uv run pytest -m decks` after building. Note ids are unique across all decks, every media file is
  in its package, sounds are referenced so Anki exports them, and no note type or note changed since the snapshot in
  `tests/snapshots`.

Every map is checked as it is drawn: no label overlaps another, is cut off or covers the inset, and the highlighted
feature is either big enough to see or magnified. Problems are logged with the map's name. `uv run pytest -m slow`
draws a sample of every kind of map and the recorded rivers, and requires these checks to pass (a few minutes). When a change to
the island frames or the decks is intended, `uv run pytest --update-snapshots` rewrites the snapshots so the change shows
up in the commit. Every push runs the tests, and a release runs them before building and the deck tests before publishing.

## Repository layout

```
src/geography/
  main.py           command line
  collect.py        the collection pipeline
  sources/          one module per data source
  languages.py      merging official and spoken languages
  cards.py          turns a country into card answers
  deck.py           builds the Anki package
  render.py, maps.py, detail.py
                    locator maps
  quality.py        reference scoring and anomaly scan
  samples.py        renders the sample cards shown in this README
  features/         Ultimate Places: selection rules, maps and deck
data/
  countries/        one JSON file per country (the exported dataset)
  flags/            flag SVGs
  maps/             locator maps for countries and cities
  places/           Ultimate Places: one JSON file per place, maps and photos
reference/          hand-checked answers for the quality check
tests/              tests, recorded HTTP answers and deck snapshots
docs/samples/       sample cards for this README
```

The built deck is not stored in the repository; it is attached to each release.

## Licence

The code is released under the [MIT licence](LICENSE). The data keeps the licences of its sources:

- Wikidata: CC0
- Wikipedia: CC BY-SA
- OpenStreetMap: ODbL
- GeoNames: CC BY
- Natural Earth: public domain
- Marine Regions (IHO sea areas): CC BY
- RESOLVE Ecoregions 2017: CC BY
- Wikimedia Commons photos: each under the licence given on its Commons page
- Unicode CLDR: Unicode License
- Speech: [Supertonic-3](https://github.com/supertone-inc/supertonic) (OpenRAIL-M) for Dutch; Piper (MIT) with the `fa_IR-ganji-medium` voice (CC0 dataset) for Persian
- restcountries, World Bank, Pew Research Center, IMF and ISO 4217 data are used under their respective terms
