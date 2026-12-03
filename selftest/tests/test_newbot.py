import types

import tbot
import tbot.newbot  # noqa: F401

# TODO: Write tests...


def test_collect_flags() -> None:
    a, b, c, d, e = (types.ModuleType(name) for name in "abcde")
    setattr(a, "FLAGS", {"foo": "the foo flag"})
    setattr(b, "FLAGS", ["not", "a", "dictionary"])
    setattr(d, "FLAGS", {"foo": "foo, from d", "bar": "the bar flag"})
    setattr(e, "FLAGS", {"i": 2, "L": 4})  # like re._parser.FLAGS
    assert tbot.newbot.collect_flags([a, b, c, d, e]) == {
        "foo": "foo, from d",
        "bar": "the bar flag",
    }
