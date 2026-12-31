"""Small finite-window checks. Requires NumPy. No asymptotic inference from fits."""
import numpy as np

for L,R in [(128,1),(65,2),(40,7),(89,10)]:
    a = np.arange(L)
    d = R+1+a[:,None]+a
    K = np.sin(np.pi*d/2)/(np.pi*d)
    sv = []
    for alpha in (0,1):
        beta = (R+alpha)%2
        h = (R+1+alpha+beta)/2
        r,c = K[alpha::2,beta::2].shape
        H = 1/(2*np.pi*(np.arange(r)[:,None]+np.arange(c)+h))
        assert np.allclose(abs(K[alpha::2,beta::2]),H)
        s = np.linalg.svd(H,compute_uv=False)
        sv.extend(s)
        assert s[0] < .5
        if (L,R,alpha)==(128,1,0):
            assert abs(s[0]-.3035590225902)<1e-12
            assert abs((.5+s[0])**2-.6457071027861)<1e-12
        # Integrate the cell kernel by its double antiderivative.
        x = np.arange(max(r,c))
        t = x[:,None]+x+h
        def f(y):
            return y*np.log(y)
        E = (f(t+1)-2*f(t)+f(t-1)-1/t)/(2*np.pi)
        assert np.linalg.eigvalsh(E).min()>-1e-10
        print(L,R,alpha,"best two-mode overlap",(.5+s[0])**2)
    assert np.allclose(np.linalg.svd(K,compute_uv=False),
                       sorted(sv+[0.]*(L-len(sv)),reverse=True))
