# map(function, iterable) --> it returns a map object --> convert it into list --> list(map(..))
def cube(lst):
  cb = []
  for n in lst:
    cb.append(n**3)
    return cb

print(cube([5,7,3]))

def cb(n):
    return n**3

cube = []
lst = [4, 6, 2]

for elem in lst:
    cube.append(cb(elem))

print(cube)