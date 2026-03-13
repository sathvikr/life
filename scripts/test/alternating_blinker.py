import golly as g
import time

g.new("blinker_test")
g.setrule("B3/S23")

g.setcell(0, 0, 1)
g.setcell(1, 0, 1)
g.setcell(2, 0, 1)

for i in range(4):
    g.show(f"Generation {g.getgen()}")
    g.update()
    time.sleep(0.6)
    g.run(1)