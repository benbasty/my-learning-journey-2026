"""Synthetic EnergicMove bookings. Each row represents one booking."""
SMALL = [
    dict(id="A", new=True, attended=True, rating=5, feedback=" FUN, fun! "),
    dict(id="B", new=True, attended=False, rating=None, feedback=""),
    dict(id="C", new=False, attended=True, rating=3, feedback="Good-music."),
]

WEEK = [
    dict(id="B01", new=True, attended=True, rating=5, feedback="Great music!"),
    dict(id="B02", new=False, attended=True, rating=4, feedback="More   Afro-house"),
    dict(id="B03", new=False, attended=False, rating=None, feedback=""),
    dict(id="B04", new=True, attended=False, rating=None, feedback="  "),
    dict(id="B05", new=False, attended=True, rating=5, feedback="Great, GREAT energy!"),
    dict(id="B06", new=True, attended=True, rating=2, feedback="Too fast..."),
    dict(id="B07", new=False, attended=True, rating=4, feedback="Music\twas great."),
    dict(id="B08", new=False, attended=True, rating=3, feedback=""),
    dict(id="B09", new=True, attended=False, rating=None, feedback=""),
    dict(id="B10", new=False, attended=True, rating=5, feedback="再来! 再来!"),
    dict(id="B11", new=False, attended=True, rating=4, feedback="!!! 123"),
    dict(id="B12", new=True, attended=True, rating=3, feedback="More basics, please."),
]

NO_SHOWS = [dict(id="N", new=False, attended=False, rating=None, feedback="")]
SILENT = [dict(id="S", new=True, attended=True, rating=1, feedback="  !!!  ")]
