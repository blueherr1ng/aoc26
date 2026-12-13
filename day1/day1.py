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
  mostfreq = []

  for offset in range(size):
    i = size-offset
    if i not in freqmap: continue

    contents = freqmap[i]
    for num in contents:
      mostfreq.append(num)
      k-=1
      if k == 0: break
    if k == 0: break

  k = 3
  leastfreq = []
  for i in range(size):
    if i not in freqmap: continue
    contents = freqmap[i]
    for num in contents:
      leastfreq.append(num)
      k-=1
      if k == 0: break
    if k == 0: break
      

  print("most frequent 3:")
  print(mostfreq)
  print(mostfreq[0]*mostfreq[1]*mostfreq[2])
  print("least frequent 3:")
  print(leastfreq)
  print(leastfreq[0]*leastfreq[1]*leastfreq[2])


