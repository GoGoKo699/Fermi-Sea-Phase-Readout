"""Gaussian spectral QFI and independent two-window bounds (NumPy)."""
import numpy as np

def kernel(i):
    return .5*np.sinc((i[:,None]-i)/2)

def compare(L,R):
    A=-np.arange(L)
    B=R+1+np.arange(L)
    C=kernel(np.r_[A,B])
    K=C[:L,L:]
    W=(K*K).sum()
    # Free-state number eigenmodes give the mixed-state unitary QFI.
    eig,U=np.linalg.eigh(C)
    eig=np.clip(eig,0,1)
    H=U[:L].T@U[:L]
    e=eig[:,None]
    den=e+eig-2*e*eig
    F=2*(((e-eig)*H)**2/np.maximum(den,1.e-14)).sum()
    sites=np.arange(-2*L+1,R+2)
    f=np.clip(np.minimum((sites+2*L-1)/L,1-sites/(R+1)),0,1)
    P=kernel(sites)
    variance=.5*(f@f)-np.sum((P*P)*f[:,None]*f[None,:])
    assert 4*W-1e-9<=F<=4*variance+1e-9
    u=R+1+np.arange(L)[:,None]
    b=np.arange(L)
    bins=np.floor(np.log2(u/(R+1))).astype(int)
    center=1.5*(R+1)*2**bins
    s=np.linalg.svd(K,compute_uv=False)
    for p in (1,2,3):
        appr=sum((center-u)**j/(center+b)**(j+1) for j in range(p))
        appr*=np.sin(np.pi*(u+b)/2)/np.pi
        rank=2*p*(1+bins.max())
        error=np.sum((appr-K)**2)
        assert np.sum(s[rank:]**2)<=error+1.e-12
        assert error<=W/9**p+1.e-12
    print(f"L={L} R={R} lower={4*W:.6f} QFI={F:.6f} upper={4*variance:.6f}")

for pair in [(64,1),(64,3),(256,5),(256,40)]:
    compare(*pair)
