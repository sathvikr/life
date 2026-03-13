import golly as g
import time

def place_cells(cells):
    for x, y in cells:
        g.setcell(x, y, 1)

def read_bit(x0, y0, w, h):
    for x in range(x0, x0 + w):
        for y in range(y0, y0 + h):
            if g.getcell(x, y) == 1:
                return 1
    return 0

def run_and_read_bit(initial_cells, steps, output_rect):
    g.new("bit_test")
    g.setrule("B3/S23")
    place_cells(initial_cells)

    for _ in range(steps):
        g.step()
        time.sleep(0.6)
        g.update()

    x0, y0, w, h = output_rect
    return read_bit(x0, y0, w, h)

initial_cells = [(0, 0), (1, 0), (2, 0)]
bit = run_and_read_bit(initial_cells=initial_cells, steps=10, output_rect=(1, -1, 1, 3))
g.note(f"Output bit: {bit}")