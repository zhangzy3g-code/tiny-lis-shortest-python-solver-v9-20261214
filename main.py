import bisect, glob
path, = glob.glob('/input/*.in')
file = open('/output' + path[6:-2] + 'out', 'w')
for line in list(open(path))[2::2]:
    best = []
    for value in map(int, line.split()):
        step = bisect.bisect_left(best, value)
        best[step:step + 1] = [value]
    print(len(best), file=file)
