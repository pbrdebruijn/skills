"""Run: python3 test_transcript.py"""
from transcript import pick_track, render


def pick(language, manual=(), auto=()):
    track = pick_track({
        "language": language,
        "subtitles": dict.fromkeys(manual),
        "automatic_captions": dict.fromkeys(auto),
    })
    return track and track[:2]


assert pick("en-US", ["ar", "en"], ["en-orig", "en"]) == ("en", False)
assert pick("nl", ["en"], ["en", "nl-orig", "nl"]) == ("nl-orig", True)
assert pick("en-US", [], ["ar-orig", "ar", "en", "en-orig"]) == ("en-orig", True)
assert pick(None, ["fr", "de"], ["en", "de-orig"]) == ("de", False)
assert pick("nl", ["fr", "en"]) == ("en", False)
assert pick("en", ["live_chat"]) is None


def event(seconds, text):
    return {"tStartMs": seconds * 1000, "segs": [{"utf8": text}]}


assert render(
    [{"tStartMs": 0}, event(1, "one\ntwo"), event(2, "\n"), event(5, "three"), event(40, "four"), event(3700, "five")],
    [{"start_time": 0, "title": "A"}, {"start_time": 5, "title": "B"}],
) == (
    "\n## A [0:00 t=0]\n[0:01 t=1] one two\n"
    "\n## B [0:05 t=5]\n[0:05 t=5] three\n[0:40 t=40] four\n[1:01:40 t=3700] five"
)
print("ok")
