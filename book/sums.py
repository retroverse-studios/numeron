"""The sums, as the app does them (packages/core/src)."""
import re
PYTH={c:i%9+1 for i,c in enumerate("ABCDEFGHIJKLMNOPQRSTUVWXYZ")}
CHAL=dict(zip("ABCDEFGHIJKLMNOPQRSTUVWXYZ",[1,2,3,4,5,8,3,5,1,1,2,3,4,5,7,8,1,2,3,4,6,6,6,5,1,7]))
HEB={c:(i%9+1)*10**(i//9) for i,c in enumerate("ABCDEFGHIJKLMNOPQRSTUVWXYZ")}
def steps(n,stop=True):
    out=[n]
    while out[-1]>9 and not(stop and out[-1] in(11,22,33)): out.append(sum(map(int,str(out[-1]))))
    return out
red=lambda n,stop=True: steps(n,stop)[-1]
def name(s,t=PYTH,only=None):
    v=[t[c] for c in s.upper() if c in t and (only is None or (c in "AEIOU")==only)]
    return sum(v),v
def life(y,m,d): return red(red(m,0)+red(d,0)+red(sum(map(int,str(y))),0))
def lifeall(y,m,d): return red(sum(map(int,f"{y}{m}{d}")))
