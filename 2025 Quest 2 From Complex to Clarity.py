
# 5/11/25


# Part 1
a = [158,57]
val = a

for i in range(2):
    print(val)
    x1 = val[0]
    x2 = val[1]
    val = [x1 * x1 - x2 * x2, x1 * x2 + x2 * x1]#21715 18012
    print(val)
    x1 = val[0]
    x2 = val[1]
    val = [x1 // 10, x2 // 10]#2171 1801
    print(val)
    x1 = val[0]
    x2 = val[1]
    val = [x1 + a[0], x2 + a[1]]
print(val)

# Part 2 (in progress)
a = [-79755,15616]
val = a
allCoords = []
correctCoords = 0

for i in range(a[0], a[0]+1010, 10):
    for j in range(a[0], a[1]+1010, 10):
        allCoords.append([i,j])

for coord in allCoords:
    print(coord)
    val = coord
    e=1
    correctCoords += 1
    for i in range(99):
        e += 1
        x1 = val[0]
        x2 = val[1]
        val = [x1 * x1 - x2 * x2, x1 * x2 + x2 * x1]
        x1 = val[0]
        x2 = val[1]
        val = [x1 // 100000, x2 // 100000]
        x1 = val[0]
        x2 = val[1]
        val = [x1 + coord[0], x2 + coord[1]]
        if val[0] < -1000000 or val[1] < -1000000 or val[0] > 1000000 or val[1] > 1000000:
            correctCoords -= 1
            break
    
print(correctCoords)













