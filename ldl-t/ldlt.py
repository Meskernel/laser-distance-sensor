"""Offline motion and current-loop calculations for integration planning."""
import argparse
import math


def sampling(speed_m_s, max_spacing_mm, rate_hz):
    if not all(math.isfinite(x) and x > 0 for x in (speed_m_s, max_spacing_mm, rate_hz)):
        raise ValueError("Speed, spacing and output rate must be positive finite values")
    return speed_m_s * 1000 / max_spacing_mm, speed_m_s * 1000 / rate_hz


def distance(current_ma, d4, d20):
    if not 4 <= current_ma <= 20:
        raise ValueError("Current outside the nominal 4–20 mA span")
    if not all(map(math.isfinite, (d4, d20))) or d4 == d20:
        raise ValueError("Use distinct finite distance endpoints")
    return d4 + (current_ma - 4) * (d20 - d4) / 16


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(dest="mode", required=True)
    for name, fields in [("rate", ["speed_m_s", "max_spacing_mm", "rate_hz"]),
                         ("loop", ["current_ma", "d4_m", "d20_m"])]:
        sub = modes.add_parser(name)
        for field in fields:
            sub.add_argument(field, type=float)
    args = parser.parse_args()
    try:
        if args.mode == "rate":
            minimum, travel = sampling(args.speed_m_s, args.max_spacing_mm, args.rate_hz)
            print(f"Minimum: {minimum:g} Hz | Travel per reading: {travel:g} mm")
            print("Meets spacing target" if args.rate_hz >= minimum else "Increase output rate")
        else:
            print(f"Distance: {distance(args.current_ma, args.d4_m, args.d20_m):g} m")
    except ValueError as error:
        parser.error(str(error))
