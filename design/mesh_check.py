"""Run after case.py to check the actual binary STL data before printing."""
from revision import slim, out
import struct
from collections import Counter
import numpy as np


# targets (extent as oriented on the bed, connected shells, Euler number)
specs={'grip-P1':((65,112,15),1,2), 'front-P1':((65,112,5.4),1,-2),
       'rear-P1':((65,112,10.5),1,-12), 'board-gauge-P1':((60,99,1.6),1,-6),
       'grip-samples-P0-P1':((65,34,28),2,4)}

if slim:
    specs={'grip-P2':((65,112,13.2),1,2), 'front-P2':((65,112,4.6),1,-2),
           'rear-P2':((65,112,9.2),1,-12), 'board-gauge-P2':((60,99,1.6),1,-8),
           'grip-samples-P1-P2':((65,32.2,28),2,4)}

def check(path, size, count, euler):
    data=path.read_bytes()
    n=struct.unpack_from('<I',data,offset=80)[0]
    assert len(data)==84+n*50
    dtype=[('norm','3f'),('xyz','(3,3)f'),('attr','<u2')]
    tri=np.frombuffer(data,offset=84,dtype=dtype)['xyz'].astype('float64')
    pts,idx=np.unique(tri.reshape(-1,3),axis=0,return_inverse=True)
    assert np.allclose(np.ptp(pts,axis=0),size,atol=.01)
    assert abs(pts[:,2].min())<.001
    edges=Counter((a,b) for t in idx.reshape(-1,3) for a,b in zip(t,[t[1],t[2],t[0]]))
    assert all(v==1 and edges[b,a]==1 and a!=b for (a,b),v in edges.items())
    assert len(pts)-len(edges)//2+n==euler
    adj=[set() for i in pts]
    for a,b in edges:
        adj[a].add(b)
    left=set(range(len(pts)))
    A,B,C=tri[:,0],tri[:,1],tri[:,2]
    cross=np.cross(B-A,C-A)
    assert np.all(np.linalg.norm(cross,axis=1)>1e-10)
    vol=np.einsum('ij,ij->i',cross,A)/6000
    nc=0
    while left:
        nc+=1
        stack=[left.pop()]
        group=[]
        while stack:
            v=stack.pop()
            group.append(v)
            stack.extend(left & adj[v])
            left.difference_update(adj[v])
        assert vol[np.isin(idx.reshape(-1,3)[:,0],group)].sum()>0
    assert nc==count
    print(path.name, 'triangles', n, 'shells', nc, 'Euler', euler,
          'size mm', size, 'volume cm^3', round(vol.sum(),3))

for name,spec in specs.items():
    check(out/(name+'.stl'),*spec)
