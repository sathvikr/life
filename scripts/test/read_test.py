import golly as g

g.new("read_test")
g.setrule("B3/S23")

g.setcell(0, 0, 1)
g.setcell(1, 0, 1)
g.setcell(2, 0, 1)

g.step()

cells = []
for x in range(-2, 4):
    for y in range(-2, 3):
        if g.getcell(x, y) == 1:
            cells.append((x, y))

g.note(str(cells))