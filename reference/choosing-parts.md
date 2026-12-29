# Choosing and naming fasteners

## The attributes, in the order to decide them

1. **Family**: machine screw or bolt, self-tapping, self-drilling, wood, concrete screw, nut, washer, anchor, rivet nut.
2. **Thread or diameter**: M6, ST4.2, 5 mm.
3. **Head**, then **drive**: pan, countersunk, button, socket cap, hex; Phillips, Pozidriv, Torx, hex socket.
4. **Length**: under the head. Countersunk screws are measured over the whole head.
5. **Material and finish**: zinc-plated steel for dry indoor use, A2 stainless for damp, A4 for salt.

A part is only orderable when all five are settled (nuts and washers have no head or length).
Write it in that order: `Machine screw, M6 x 30, hex head, zinc-plated`.

Do not multiply every attribute out. Fix head, drive and material to one default per family, then vary
only thread and length. Add a second head only for a named use.

## Machine screws

- Common lengths: 6, 8, 10, 12, 16, 20, 25, 30, 35, 40, 45, 50, 60, 70, 80, 100 mm.
- Length for a through-bolt: material thickness + washers + nut height + about two thread pitches. Round **up**.
- Stock nuts and washers at least equal to the screws of that thread; two washers per through-bolt.
- M10 and M12 nuts come in two spanner sizes (ISO 16/18, DIN 17/19). Keep to one.

Dimensions: `metric-sizes.json`.

## Self-tapping screws are not M sizes

They are sold by outside diameter (ST) or gauge number, and do not take a nut. A request for "M8
self-tapping" needs a question: a large self-tapper, a lag (coach) screw, or a machine screw?

| ST | 2.9 | 3.5 | 3.9 | 4.2 | 4.8 | 5.5 | 6.3 |
|---|---|---|---|---|---|---|---|
| Gauge | 4 | 6 | 7 | 8 | 10 | 12 | 14 |

ST8 also exists; it is uncommon in shops. (This table is general knowledge, not checked against ISO 1478.)

## Wall anchors

- A plug's nominal diameter is its drill diameter: a 10 mm hole takes a 10 mm plug.
- If a hole has wobbled oversize, measure it and go up to the plug that fills it.
- The screw range and load come from the maker's packet or datasheet. Never guess them.
- Concrete and solid block: nylon plug or concrete screw. Hollow wall: a hollow-wall or toggle anchor.
- Anything whose failure could hurt someone (furniture anti-tip, heavy shelves, overhead): use the
  maker's rated anchor and stated load, and say so on the list.

## Identifying a part the user can only describe

- Washer: hole and outside diameter, matched against `washer` and `washer_large`. The hole is slightly
  larger than the thread, so a 5.3 mm hole is an M5 washer.
- Nut: width across flats. Screw: outside thread diameter, then pitch.
- If the measurements fit two sizes, or none, list it under "check in store: take a sample".
