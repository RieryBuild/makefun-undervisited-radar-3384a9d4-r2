import json, math, os, sys

def med(a):
    s = sorted(a)
    n = len(s)
    return s[n // 2] if n % 2 else (s[n // 2 - 1] + s[n // 2]) / 2

def slp(p):
    p = [(i, y) for i, y in p if y]
    n = len(p)
    if n < 2:
        return None
    x = [i for i, _ in p]
    y = [math.log(v + 1) for _, v in p]
    a = sum(x)
    b = sum(i * i for i in x)
    c = sum(y)
    d = sum(i * v for i, v in zip(x, y))
    e = n * b - a * a
    s = (n * d - a * c) / e if e else 0.0
    return max(-0.2, min(0.2, s))

def cln(p):
    for _ in range(3):
        v = [y for _, y in p]
        m = med(v)
        if m <= 0:
            break
        x = max(v)
        if x <= 3 * m or len(p) - v.count(x) < 3:
            break
        p = [(i, y) for i, y in p if y != x]
    return p

def rank(g):
    f = t = 0
    e = []
    for x in g:
        d = x["daily_visits"]
        h = len(d) // 2
        f += sum(d[:h])
        t += sum(d[h:])
        if x["days_since_release"] >= 14:
            a = sum(d[:3]) / 3
            b = sum(d[-3:]) / 3
            if a:
                e.append(b / a)
    p = t / f if f else 1.0
    v = med(e) if e else p
    if v < 0.85 and p < 1.10:
        return []
    o = []
    for x in g:
        if x["visits"] >= 25000:
            continue
        q = cln(list(enumerate(x["daily_visits"])))
        while q and not q[0][1]:
            q.pop(0)
        w = [y for _, y in q]
        z = sum(1 for y in w if y)
        s = slp(q)
        l = sum(w[-3:]) / 3 if w else 0.0
        fv = min(x["favorites"] / x["visits"], 0.08) if x["visits"] else 0
        se = min(x["avg_session_min"], 25)
        if z >= 5 and s is not None:
            r = 10 * s + math.log(l + 1) + 5 * fv + 0.03 * se
        else:
            r = math.log(l + 1)
            if z >= 2 and x["days_since_release"] and (s is None or s >= 0):
                r += 0.5 * math.log(14 / x["days_since_release"])
        if r >= 8.25:
            o.append((-r, x["id"]))
    o.sort()
    return [i for _, i in o[:10]]

def go(a, b):
    with open(a) as fh:
        s = json.load(fh)
    g = s.get("games", []) if isinstance(s, dict) else s
    with open(b, "w") as fh:
        json.dump({"ranked": rank(g)}, fh)
        fh.write("\n")

if __name__ == "__main__":
    if len(sys.argv) >= 3:
        go(sys.argv[1], sys.argv[2])
    else:
        os.makedirs("/output", exist_ok=True)
        for n in sorted(os.listdir("/input")):
            if n.endswith(".in"):
                go("/input/" + n, "/output/" + n[:-3] + ".out")
