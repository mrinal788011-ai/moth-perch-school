"""Watch a moth learn a route across a greenhouse."""
import argparse
import random

MAP = ("S..#", ".#..", ".!#.", "...F")
MOVES = ((0, -1), (1, 0), (0, 1), (-1, 0))
GLYPHS = "^>v<"


def step(pos, action):
    x, y = pos
    dx, dy = MOVES[action]
    nx, ny = x + dx, y + dy
    if not (0 <= nx < 4 and 0 <= ny < 4) or MAP[ny][nx] == "#":
        return pos, -2, False
    tile = MAP[ny][nx]
    return (nx, ny), {"!": -12, "F": 15}.get(tile, -1), tile in "!F"


def best(table, pos):
    return max(range(4), key=table[pos].__getitem__)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=7)
    parser.add_argument("--episodes", type=int, default=500)
    args = parser.parse_args()
    if args.episodes < 0:
        parser.error("Episodes must be nonnegative.")
    rng = random.Random(args.seed)
    table = {(x, y): [0.0] * 4 for y in range(4) for x in range(4)}
    for _ in range(args.episodes):
        pos = (0, 0)
        for _ in range(40):
            action = rng.randrange(4) if rng.random() < 0.3 else best(table, pos)
            nxt, reward, done = step(pos, action)
            target = reward if done else reward + 0.9 * max(table[nxt])
            table[pos][action] += 0.4 * (target - table[pos][action])
            pos = nxt
            if done:
                break
    for y, row in enumerate(MAP):
        print(" ".join(GLYPHS[best(table, (x, y))] if tile in ".S" else tile
                       for x, tile in enumerate(row)))
    pos = (0, 0)
    route = [pos]
    for _ in range(20):
        pos, reward, done = step(pos, best(table, pos))
        route.append(pos)
        if done:
            break
    print("Flight:", " -> ".join(map(str, route)))
    print("Flower reached." if pos == (3, 3) else "Flight unsuccessful.")


if __name__ == "__main__":
    main()
