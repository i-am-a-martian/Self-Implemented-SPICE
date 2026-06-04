"""components array =[[node1,node2, value, type]]
    Same as .NET LIST 
"""
netlist=[
        [0,2,15,'V'],
        [0,1,5,'R'],
        [1,2,10,'R']
##        [2,3,15,'V'],
##       [3,4,5,'R']
    ]

"""
nodes array= [
                at index i i^th node is present
                i: [node2, value,type]
                        ]
"""
n=3
nodes=[ [] for node in range(n)]
for component in netlist:
    node1=component[0]
    node2=component[1]
    val=component[2]
    ctype=component[3]
    nodes[node1].append([node2,val,ctype])
    nodes[node2].append([node1,val,ctype])
    
print(nodes[:])
GND=2
g=[[0 for i in range(n)] for i in range(n)]
h=[0 for i in range(n)]
##KCL
for i in range(len(nodes)):
    node=nodes[i]
    if (i==GND):
        g[i][i]=1
        continue
    for component in node:
        node2=component[0]
        if component[2]=="V":
            if node2==GND:
                g[i][i]=1
                h[i]=component[1]
                break
        else:
            g[i][i]+=((1.0)/component[1])
            g[i][node2]-=((1.0)/component[1])

print(g)
print(h)
import numpy as np
g=np.array(g)
h=np.array(h)
g_inv=np.linalg.inv(g)
print(g_inv)
Ans= g_inv*h
print(Ans)
##print(h)
##
###calculate g inverse
##
##
###calculate g_inv*h
##
###print ans
