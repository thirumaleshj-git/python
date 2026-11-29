colors = ("red", "green", "blue")

shapes = ("circle", "square", "triangle")
art = colors + shapes
print(art)


result = ()
for i in range(1, 4):
    result = result + colors
print(result)