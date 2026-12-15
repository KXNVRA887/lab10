from math import isclose

from models import Producer as WellType
from models import Bush, IdleWell


def ex1():
    a = WellType("А-12", 120, 0.35)
    b = WellType("Б-7", 90, 0.50)
    alias = a
    alias.wct = 0.20
    print(alias is a, a is b)
    print(a.wct, b.wct, alias.wct)
    assert alias is a and a is not b
    assert (a.wct, b.wct) == (0.20, 0.50)


def ex2():
    for q, wct in [(120, 0), (120, 0.35), (120, 1), (0, 0.35)]:
        w = WellType("Тест", q, wct)
        print(f"wct={wct} Qж={q} Qн={w.oil_rate():.2f} Qв={w.water_rate():.2f}")
        assert isclose(w.oil_rate() + w.water_rate(), q, abs_tol=1e-9)


def ex3():
    w = WellType("Тест", 120, 0.35)
    for bad in (-0.01, 1.01, 35):
        try:
            w.wct = bad
        except ValueError as err:
            print(f"{bad}: {err}; wct={w.wct}, Qн={w.oil_rate():.2f}")
        assert w.wct == 0.35
    w.wct = 0.40
    print(f"0.4: wct={w.wct}, Qн={w.oil_rate():.2f}, Qв={w.water_rate():.2f}")
    assert isclose(w.oil_rate(), 72) and isclose(w.water_rate(), 48)


def ex4():
    for percent in (35, 0, 100, 101):
        try:
            w = WellType.from_percent("Тест", 120, percent)
            print(f"{percent}%: Qн={w.oil_rate():.2f} Qв={w.water_rate():.2f}")
        except ValueError as err:
            print(f"{percent}%: {err}")
            assert percent == 101
        else:
            assert percent != 101
            same = WellType("Тест", 120, percent / 100)
            assert w.oil_rate() == same.oil_rate()


def ex5():
    # N = 10: А-12 Qж = 140, wct = 0.6
    for name, q, wct, oil in [("Б-7", 90, 0.50, 45), ("А-12", 120, 0.35, 78),
                              ("А-12", 140, 0.60, 56)]:
        w = WellType(name, q, wct)
        assert isclose(w.oil_rate() + w.water_rate(), w.q_liq, abs_tol=1e-9)
        assert isclose(w.oil_rate(), oil, abs_tol=1e-9)
        print(f"{name} (Qж={q}): баланс выполнен, Qн={w.oil_rate():.2f}")


def ex6():
    a, b = Bush("К-1"), Bush("К-2")
    a.wells.append(WellType("А-12", 140, 0.6))
    print(len(a.wells), len(b.wells), a.wells is b.wells)
    assert (len(a.wells), len(b.wells)) == (1, 0)
    shared = []
    c, d = Bush("К-1", shared), Bush("К-2", shared)
    c.wells.append(WellType("А-12", 140, 0.6))
    print(len(c.wells), len(d.wells), c.wells is d.wells)
    assert c.wells is d.wells


def ex7():
    bush = Bush("К-1")
    bush.wells.append(WellType("А-12", 140, 0.6))
    before = len(bush.wells), bush.total_oil()
    bush.wells.append(IdleWell("П-1"))
    after = len(bush.wells), bush.total_oil()
    print(f"до: {before[0]} скв., {before[1]:.2f}; после: {after[0]} скв., {after[1]:.2f}")
    assert after == (before[0] + 1, before[1])


if __name__ == "__main__":
    for number, check in enumerate((ex1, ex2, ex3, ex4, ex5, ex6, ex7), 1):
        print(f"--- Упражнение {number} ---")
        check()
    print("Все проверки пройдены")
