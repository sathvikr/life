import golly as g
import time

def place_cells(cells):
    for x, y in cells:
        g.setcell(x, y, 1)

def read_rect(x0, y0, w, h):
    live = []
    for x in range(x0, x0 + w):
        for y in range(y0, y0 + h):
            if g.getcell(x, y) == 1:
                live.append((x, y))
    return live

def run_and_read(initial_cells, steps, rect):
    g.new("harness_test")
    g.setrule("B3/S23")

    place_cells(initial_cells)

    for _ in range(steps):
        g.step()
        time.sleep(0.6)
        g.update()
        
    x0, y0, w, h = rect
    return read_rect(x0, y0, w, h)

# blinker
initial_cells = [(0, 0), (1, 0), (2, 0)]
rect = (-2, -2, 6, 6)

result = run_and_read(initial_cells, 10, rect)
g.note(str(result))