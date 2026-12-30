import random
from collections import Counter
from xep import xep

random.seed(2026)
for lan in range(1, 1001):
    ds = [random.randint(1, 5) for _ in range(random.randint(0, 8))]
    ra = xep(ds)
    dung_thu_tu = all(a <= b for a, b in zip(ra, ra[1:]))
    du_nguoi = Counter(ra) == Counter(ds)
    if not (dung_thu_tu and du_nguoi):
        print(f"Lần {lan}: vào {ds}")
        print(f"        ra  {ra}")
        print(f"đúng thứ tự: {dung_thu_tu}, đủ người: {du_nguoi}")
        break
else:
    print("1000 danh sách: giữ đủ lời hứa")
