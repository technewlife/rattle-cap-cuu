import bisect


def xep(ds):
    """Xếp bệnh nhân: số 1 nặng nhất, lên trước."""
    ra = []
    for muc in ds:
        cho = bisect.bisect_left(ra, muc)
        if cho < len(ra) and ra[cho] == muc:
            ra[cho] = muc
        else:
            ra.insert(cho, muc)
    return ra
