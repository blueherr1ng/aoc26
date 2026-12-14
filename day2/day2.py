with open("program.txt", "r") as f:
  instructions = list([elem.strip() for elem in f.readlines()][0])
  # print(instructions)

  #part 1
  def get_col(num):
    if num == 0: return 'r'
    if num == 1: return 'o'
    if num == 2: return 'y'
    if num == 3: return 'g'
    if num == 4: return 'b'
    if num == 5: return 'v'

  dist = 0
  for c in instructions:
    target = c
    if get_col(dist%6)==c:
      dist+=6
    else:
      while get_col(dist%6)!=target:
        dist+=1
  print(dist)

  #print2
  #get longest dist possible from an instruction

