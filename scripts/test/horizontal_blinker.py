import golly as g

g.new("blinker_test")
g.setrule("B3/S23")

# horizontal blinker
g.setcell(0, 0, 1)
g.setcell(1, 0, 1)
g.setcell(2, 0, 1)

g.show("Before stepping")
g.update()

g.run(1)   # advance 1 generation
g.show("After 1 generation")
g.update()