
with open("input") as f:
    lines = [line.strip() for line in f]

lines.remove("")


def pt_one():
    res = 0
    for i, _ in enumerate(lines):
        l, w, h = map(int, lines[i].split("x"))
        fst, snd, thd = l*w, w*h, h*l
        smallest = min([fst, snd, thd])
        res += (2*fst) + (2*snd) + (2*thd) + smallest

    return res


if __name__ == "__main__":
    print(pt_one())
