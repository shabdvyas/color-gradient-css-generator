"""Colour gradient CSS generator."""
def hex_to_rgb(h): h=h.lstrip("#"); return tuple(int(h[i:i+2],16) for i in (0,2,4))
def rgb_to_hex(rgb): return "#%02x%02x%02x"%tuple(max(0,min(255,round(c))) for c in rgb)
def ramp(stops,steps):
    cols=[hex_to_rgb(s) for s in stops]; out=[]
    for i in range(steps):
        pos=i/(steps-1)*(len(cols)-1); lo=int(pos); hi=min(lo+1,len(cols)-1); f=pos-lo
        out.append(rgb_to_hex(tuple(cols[lo][c]+(cols[hi][c]-cols[lo][c])*f for c in range(3))))
    return out
def css(stops,angle=90):
    parts=", ".join(f"{c} {round(100*i/(len(stops)-1))}%" for i,c in enumerate(stops))
    return f"background: linear-gradient({angle}deg, {parts});"
def demo():
    stops=["#ff512f","#dd2476","#7b2ff7"]
    print(css(stops,135)); print("Ramp:",ramp(stops,9))
    print("Sunset CSS:",css(["#f7971e","#ffd200"],45))
if __name__=="__main__": demo()
