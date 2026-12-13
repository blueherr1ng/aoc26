with open("input.txt", "r") as f:
  content = f.readlines()
  clean = [int(elem.strip()) for elem in content]

  keyfreqmap = {}
  for n in clean:
    keyfreqmap[n] = keyfreqmap.get(n, 0) + 1

  freqmap = {}
  for n, freq in keyfreqmap.items():
    if freq not in freqmap:
      freqmap[freq] = []
    freqmap[freq].append(n)

  #iterate
  size = len(clean)
  k = 3
  sol = []

  for offset in range(size):
    i = size-offset
    if i not in freqmap: continue

    contents = freqmap[i]
    for num in contents:
      sol.append(num)
      k-=1
      if k == 0: break
    if k == 0: break

  print(sol)
  print(sol[0]*sol[1]*sol[2])

