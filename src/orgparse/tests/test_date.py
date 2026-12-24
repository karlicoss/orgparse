import datetime as dt

from orgparse.date import (
    OrgDate,
    OrgDateClock,
    OrgDateClosed,
    OrgDateDeadline,
    OrgDateScheduled,
)


def test_date_as_string() -> None:
    testdate = dt.date(2021, 9, 3)
    testdate2 = dt.date(2021, 9, 5)
    testdatetime = dt.datetime(2021, 9, 3, 16, 19, 13)
    testdatetime2 = dt.datetime(2021, 9, 3, 17, 0, 1)
    testdatetime_nextday = dt.datetime(2021, 9, 4, 0, 2, 1)

    assert str(OrgDate(testdate)) == "<2021-09-03 Fri>"
    assert str(OrgDate(testdatetime)) == "<2021-09-03 Fri 16:19>"
    assert str(OrgDate(testdate, active=False)) == "[2021-09-03 Fri]"
    assert str(OrgDate(testdatetime, active=False)) == "[2021-09-03 Fri 16:19]"

    assert str(OrgDate(testdate, testdate2)) == "<2021-09-03 Fri>--<2021-09-05 Sun>"
    assert str(OrgDate(testdate, testdate2)) == "<2021-09-03 Fri>--<2021-09-05 Sun>"
    assert str(OrgDate(testdatetime, testdatetime2)) == "<2021-09-03 Fri 16:19--17:00>"
    assert str(OrgDate(testdate, testdate2, active=False)) == "[2021-09-03 Fri]--[2021-09-05 Sun]"
    assert str(OrgDate(testdate, testdate2, active=False)) == "[2021-09-03 Fri]--[2021-09-05 Sun]"
    assert str(OrgDate(testdatetime, testdatetime2, active=False)) == "[2021-09-03 Fri 16:19--17:00]"

    assert str(OrgDateScheduled(testdate)) == "<2021-09-03 Fri>"
    assert str(OrgDateScheduled(testdatetime)) == "<2021-09-03 Fri 16:19>"
    assert str(OrgDateDeadline(testdate)) == "<2021-09-03 Fri>"
    assert str(OrgDateDeadline(testdatetime)) == "<2021-09-03 Fri 16:19>"
    assert str(OrgDateClosed(testdate)) == "[2021-09-03 Fri]"
    assert str(OrgDateClosed(testdatetime)) == "[2021-09-03 Fri 16:19]"

    assert str(OrgDateClock(testdatetime, testdatetime2)) == "[2021-09-03 Fri 16:19]--[2021-09-03 Fri 17:00]"
    assert str(OrgDateClock(testdatetime, testdatetime_nextday)) == "[2021-09-03 Fri 16:19]--[2021-09-04 Sat 00:02]"
    assert str(OrgDateClock(testdatetime)) == "[2021-09-03 Fri 16:19]"


def test_date_as_datetime() -> None:
    testdate = (2021, 9, 3)
    testdatetime = (2021, 9, 3, 16, 19, 13)

    assert OrgDate._as_datetime(dt.date(*testdate)) == dt.datetime(*testdate, 0, 0, 0)
    assert OrgDate._as_datetime(dt.datetime(*testdatetime)) == dt.datetime(*testdatetime)


def test_has_overlap_is_symmetric() -> None:
    inner = OrgDate((2012, 2, 10), (2012, 2, 15))
    outer = OrgDate((2012, 2, 1), (2012, 2, 20))
    later = OrgDate((2012, 2, 16), (2012, 2, 18))
    assert outer.has_overlap(inner)
    assert inner.has_overlap(outer)
    assert not inner.has_overlap(later)
    assert not later.has_overlap(inner)
