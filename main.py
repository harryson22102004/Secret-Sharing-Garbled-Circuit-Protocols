import secrets, functools
PRIME = 2**127 - 1
 
def split_secret(secret, t, n):
    coeffs = [secret] + [secrets.randbelow(PRIME) for _ in range(t-1)]
    return [(i, sum(c*pow(i,k,PRIME) for k,c in enumerate(coeffs))%PRIME)
            for i in range(1,n+1)]
 
def reconstruct(shares):
    def lagrange(i, xs):
        xi,_ = xs[i]
        num = functools.reduce(lambda a,b:a*b%PRIME,
                [(0-xj)%PRIME for j,(xj,_) in enumerate(xs) if j!=i],1)
        den = functools.reduce(lambda a,b:a*b%PRIME,
                [(xi-xj)%PRIME for j,(xj,_) in enumerate(xs) if j!=i],1)
        return num*pow(den,PRIME-2,PRIME)%PRIME
    return sum(y*lagrange(i,shares)%PRIME for i,(_,y) in enumerate(shares))%PRIME
 
secret=999999
sh=split_secret(secret,3,5)
print("Recovered:",reconstruct(sh[:3]),"==",secret, "→", reconstruct(sh[:3])==secret)
 import os,hashlib
def garble_and(wx,wy,wz):
    tt=[(0,0,0),(0,1,0),(1,0,0),(1,1,1)]
    return [hashlib.sha256(wx[a]+wy[b]).digest()[:1] for a,b,c in tt]
wx=[os.urandom(16),os.urandom(16)]; wy=[os.urandom(16),os.urandom(16)]
wz=[os.urandom(16),os.urandom(16)]
print("Garbled AND rows:", len(garble_and(wx,wy,wz)))
