
with open("input", "r") as f:
    input = f.readline()

input = input.strip()

def pt_one():
    res = 0
    for i in input:
        if i == "(":
            res += 1
        elif i == ")":
            res -= 1
    return res


def pt_two():
    pos = 0
    res = 0
    for i in input:
        if res == -1:
            return pos
        pos += 1
        if i == "(":
            res += 1
            print(res)
        elif i == ")":
            res -=1
            print(res)
    return pos


if __name__ == "__main__":
    # pt_one()
    print(pt_two())
