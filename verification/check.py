"""Direct contraction in the computational basis. No transfer matrices."""
import numpy as np
from itertools import product
Y = np.kron([[0,-1j],[1j,0]],[[0,-1j],[1j,0]])
def concurrence(r):
    z = np.sqrt(np.maximum(0,np.linalg.eigvals(r@Y@r.conj()@Y).real))
    return max(0,2*max(z)-sum(z))
def contract(n,t,bras):
    words = np.array(list(product([0,1],repeat=n)))
    signs = (-1.)**(words[:,:-1]*words[:,1:]).sum(1)
    p = signs.copy()
    for i,b in enumerate(bras,1): p=p*b[words[:,i]]
    a = np.zeros((4,len(p)),complex)
    a[2*words[:,0]+words[:,-1],np.arange(len(p))]=p
    r=a@(t**np.sum(words[:,None]!=words[None,:],2))@a.conj().T
    return concurrence(r/r.trace())
rng=np.random.default_rng(139)
for n in range(2,9):
    for t in (.45,.8,.93):
        c=max(0,(t**(n//2)+t**((n+1)//2)+t**n-1)/2)
        assert abs(contract(n,t,[np.ones(2)]*(n-2))-c)<2e-7
        for _ in range(4):
            b=rng.normal(size=(n-2,2))+1j*rng.normal(size=(n-2,2))
            assert contract(n,t,b)<c+2e-7
assert contract(8,.8,[np.ones(2)]*6)<1e-8<.8**8
print('Path contractions and the eight-site cutoff passed.')

# A nonuniform chain for which the uniform-basis prescription loses.
# Evaluate the density matrix directly, including the endpoint noise.
n = 4
words = np.array(list(product([0,1],repeat=n)))
amplitude = (-1.)**(words[:,:-1]*words[:,1:]).sum(1) / 4
differences = (words[:,None,:] != words[None,:,:])
dephasing = .8**(differences @ np.array([3,1,1,3]))
thermal = np.outer(amplitude,amplitude)*dephasing
assert abs(np.trace(thermal)-1)<1e-12
total = 0
for phase in (1, 1j):
    for a,b in product((1,-1),repeat=2):
        bra=np.kron([1,a*phase],[1,b*phase])/2
        op=np.kron(np.kron(np.eye(2),bra),np.eye(2))
        out=op@thermal@op.conj().T
        prob=np.trace(out).real
        assert abs(prob-.25)<1e-12
        c=concurrence(out/prob)
        if phase==1:
            assert c<1e-8
        else:
            assert abs(c-.0297152)<2e-7
            total+=prob*c
assert abs(total-.0297152)<2e-7
print('Four-site nonuniform chain: X gives zero, Y gives %.7f.' % total)
