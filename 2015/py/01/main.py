
with open("input", "r") as f:
    inputs = f.readline()

inputs = inputs.strip()


def pt_one():
    res = 0
    for i in inputs:
        if i == "(":
            res += 1
        elif i == ")":
            res -= 1
    return res


def pt_two():
    pos = 0
    res = 0
    for i in inputs:
        if res == -1:
            return pos
        pos += 1
        if i == "(":
            res += 1
        elif i == ")":
            res -=1
    return pos


if __name__ == "__main__":
    # print(pt_one())
    print(pt_two())
