#Write a python program to implement Greedy Best Search for the given graph

import sys
def calcpathcost(path):
  pathcost=0

  for i in range (1,len(path)):
    edge=path[i-1]+path[i]
    stepcost=cost[edge]
    pathcost=pathcost+stepcost
  return pathcost

def GBFS():
  expanded=[]
  pathq=[start]
  fringe=[start]
  f=h[start]
  fn=[f]
  while fringe:
    m=min(fn) #element with minimum fn value
    m1=fn.index(m)
    node = fringe.pop(m1)
    fn.pop(m1)
    path=pathq.pop(m1)
    if(node==goal):
      print("Goal Found!!!!!")
      print("Solution Path:",path)
      pathcost=calcpathcost(path)
      print("Path Cost:",pathcost)
      break
    else:
      neighbours = graph[node]
      for n in neighbours:
         fringe.append(n)
         new_path=list(path)
         new_path.append(n)
         pathq.append(new_path)
         #gn = calculatepathcost(path)
         fn.append(h[n])
         expanded.append(node)


graph={'a':['b','c'],'b':['c','d','e'],'c':['d','e'],'d':['g'],'e':['d','g']}

cost={'ab':5,'ac':2,'bc':6,'bd':2,'be':8,'cd':7,'ce':6,'dg':6,'ed':5,'eg':4}
h={ 'a':9, 'b':6, 'c':8, 'd':4, 'e':4, 'g':0}

start='a'
goal='g'

GBFS()

