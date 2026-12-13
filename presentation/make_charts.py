"""Charts for the class presentation "Everest: Beyond the Summit".

Run from anywhere:  python presentation/make_charts.py
Reads data/processed/everest_clean.csv and aggregated/everest_by_decade.csv
and writes six PNGs to presentation/charts/.
"""
import numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from scipy.stats import gaussian_kde
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=str(HERE.parent)+"/"
OUT=str(HERE/"charts"); Path(OUT).mkdir(exist_ok=True)
BG="#F3F5F2"; INK="#14202E"; SOFT="#4A5868"; GRID="#D9DFE3"
BLUE="#2E6DA4"; ORANGE="#E4762B"; PURPLE="#7A5BA6"; GREEN="#3A9A6E"; SNOW="#FFFFFF"
plt.rcParams.update({"font.family":"Segoe UI","font.size":15,"text.color":INK,"axes.labelcolor":SOFT,
 "xtick.color":SOFT,"ytick.color":SOFT,"axes.edgecolor":GRID,"figure.facecolor":BG,"axes.facecolor":BG,
 "savefig.facecolor":BG})
d=pd.read_csv(ROOT+"data/processed/everest_clean.csv",parse_dates=["highpoint_date"])
def save(fig,name): fig.savefig(f"{OUT}/{name}.png",dpi=160,bbox_inches="tight",pad_inches=0.15); plt.close(fig)
def clean(ax):
    for s in ["top","right","left"]: ax.spines[s].set_visible(False)

# 1 Ridgeline mountain range: highpoint altitude by decade
fig,ax=plt.subplots(figsize=(10,6.4))
decs=[1920,1930,1950,1960,1970,1980,1990,2000,2010]
xs=np.linspace(4800,9050,500); step=0.62
cm=matplotlib.colors.LinearSegmentedColormap.from_list("m",["#A9C4DA",BLUE,"#14324F"])
for i,dec in enumerate(decs):
    v=d.loc[(d.year//10*10==dec),"highpoint_metres"].dropna().values
    k=gaussian_kde(v,bw_method=0.18)(xs); k=k/k.max()*1.25
    base=(len(decs)-1-i)*step
    col=cm(i/(len(decs)-1))
    ax.fill_between(xs,base,base+k,color=col,zorder=i*2,lw=0)
    # snow caps: upper part of each ridge
    ax.plot(xs,base+k,color=BG,lw=2,zorder=i*2+1)
    ax.text(4760,base+0.08,f"{dec}s",ha="right",va="bottom",fontsize=15,color=INK,fontweight="bold")
    ax.text(9130,base+0.08,f"n={len(v):,}",ha="left",va="bottom",fontsize=12,color=SOFT)
ax.axvline(8849,color=ORANGE,lw=2,ls=(0,(4,3)),zorder=40)
ax.text(8800,len(decs)*step+0.55,"Summit 8,849 m",color=ORANGE,ha="right",fontsize=15,fontweight="bold")
ax.set_xlim(4300,9600); ax.set_ylim(-0.1,len(decs)*step+0.9); ax.set_yticks([])
ax.set_xticks([5000,6000,7000,8000,8849]); ax.set_xticklabels(["5,000 m","6,000","7,000","8,000","8,849"])
clean(ax); ax.set_xlabel("Highest point each member reached (metres)")
save(fig,"ridgeline")

# 2 Summit-day calendar heatmap: summits per day in May, 2000-2019
s=d[d.success & d.highpoint_date.notna()].copy()
m=s[(s.highpoint_date.dt.month==5)&(s.year>=2000)]
tab=m.groupby([m.year,m.highpoint_date.dt.day]).size().unstack(fill_value=0).reindex(index=range(2000,2020),columns=range(1,32),fill_value=0)
fig,ax=plt.subplots(figsize=(11,6.2))
cmap=matplotlib.colors.LinearSegmentedColormap.from_list("s",["#E9EEF2","#9CC0DC",BLUE,"#0F2A47"])
im=ax.imshow(tab.values,aspect="auto",cmap=cmap,vmin=0,vmax=tab.values.max())
ax.set_yticks(range(20)); ax.set_yticklabels([str(y) if y%2==0 or y==2019 else "" for y in tab.index])
ax.set_xticks(range(0,31,2)); ax.set_xticklabels([str(i+1) for i in range(0,31,2)])
ax.set_xlabel("Day of May"); 
for sp in ax.spines.values(): sp.set_visible(False)
ax.tick_params(length=0)
ax.set_xticks(np.arange(-.5,31,1),minor=True); ax.set_yticks(np.arange(-.5,20,1),minor=True)
ax.grid(which="minor",color=BG,lw=2); ax.tick_params(which="minor",length=0)
top=tab.stack().sort_values(ascending=False).head(1)
(yy,dd),vv=top.index[0],top.iloc[0]
ax.annotate(f"{vv} summits in one day\n{dd} May {yy}",xy=(dd-1,yy-2000),xytext=(2.5,yy-2000-3.2),
  fontsize=14,color=INK,fontweight="bold",arrowprops=dict(arrowstyle="-",color=ORANGE,lw=2),
  bbox=dict(boxstyle="round,pad=0.3",fc=BG,ec=ORANGE,lw=1.5))
ax.add_patch(plt.Rectangle((dd-1.5,yy-2000-.5),1,1,fill=False,ec=ORANGE,lw=3))
cb=fig.colorbar(im,ax=ax,fraction=0.025,pad=0.02); cb.outline.set_visible(False); cb.set_label("Summits recorded that day")
save(fig,"calendar")
print("Busiest summit day:",dd,"May",yy,"-",vv,"summits | May share of all summits:",round(len(s[s.highpoint_date.dt.month==5])/len(s)*100,1),"%")

# 3 Death altitude on mountain profile
dd_=d[d.died & d.death_height_metres.notna()].copy()
grp={"Avalanche":"Avalanche & icefall","Icefall collapse":"Avalanche & icefall","Falling rock / ice":"Avalanche & icefall",
"Fall":"Falls & crevasses","Crevasse":"Falls & crevasses","AMS":"Altitude & cold","Exhaustion":"Altitude & cold",
"Exposure / frostbite":"Altitude & cold"}
dd_["g"]=dd_.death_cause.map(grp).fillna("Other / unknown")
cols={"Avalanche & icefall":BLUE,"Falls & crevasses":ORANGE,"Altitude & cold":PURPLE,"Other / unknown":GREEN}
marks={"Avalanche & icefall":"o","Falls & crevasses":"^","Altitude & cold":"s","Other / unknown":"D"}
fig,ax=plt.subplots(figsize=(11.5,6.6))
# mountain silhouette behind
px=[1918,1935,1950,1965,1975,1985,1992,2000,2007,2013,2019,2022]
py=[4200,5600,6300,7200,7900,8849,8100,7400,8000,6800,5500,4200]
ax.add_patch(Polygon(list(zip(px,py))+[(2022,4000),(1918,4000)],closed=True,fc="#E6EBEF",ec="none",zorder=0))
ax.add_patch(Polygon([(1979,8300),(1985,8849),(1990,8350),(1987,8450),(1984,8380),(1982,8460)],closed=True,fc=SNOW,ec="none",zorder=0))
camps=[(5364,"Base Camp"),(5800,"Khumbu Icefall"),(6400,"Camp 2"),(7950,"Camp 4 / South Col"),(8849,"Summit")]
for h,lab in camps:
    ax.axhline(h,color=GRID,lw=1,zorder=1); ax.text(2021.3,h,lab,va="center",fontsize=12,color=SOFT)
rng=np.random.default_rng(3)
for g in cols:
    sub=dd_[dd_.g==g]
    ax.scatter(sub.year+rng.uniform(-.35,.35,len(sub)),sub.death_height_metres,s=70,c=cols[g],marker=marks[g],
      edgecolors=BG,linewidths=1.5,label=f"{g} ({len(sub)})",zorder=3)
ax.set_xlim(1918,2021); ax.set_ylim(4000,9200)
ax.set_yticks([5000,6000,7000,8000]); ax.set_yticklabels(["5,000 m","6,000","7,000","8,000"])
clean(ax); ax.legend(loc="upper left",frameon=False,fontsize=14,ncol=2,bbox_to_anchor=(0,1.15),markerscale=1.4)
ax.set_xlabel("Year")
save(fig,"deaths")
print("Deaths by cause group:", dd_.g.value_counts().to_dict(), "| at or above 8,000 m:", int((dd_.death_height_metres>=8000).sum()))

# 4 Subset pyramid (funnel shaped like a stepped mountain)
steps=[("All records",21813),("Not hired",15083),("Climber role",11288),("Spring season",9255),("2000–2019",6890),("Expeditions with both\noxygen groups",4458)]
fig,ax=plt.subplots(figsize=(8.6,6.6))
mx=21813
for i,(lab,n) in enumerate(steps):
    w=n/mx; y=i
    col=cm(0.25+0.75*i/(len(steps)-1)) if i<len(steps)-1 else ORANGE
    ax.add_patch(plt.Rectangle((-w/2,y-0.4),w,0.8,fc=col,ec="none"))
    ax.text(-0.55,y,lab,ha="right",va="center",fontsize=15,color=INK)
    ax.text(0, y, f"{n:,}",ha="center",va="center",fontsize=16,color=SNOW,fontweight="bold")
ax.add_patch(Polygon([(-0.06,5.45),(0,5.85),(0.06,5.45)],fc=ORANGE))
ax.set_xlim(-1.15,0.55); ax.set_ylim(-0.6,6); ax.axis("off")
save(fig,"pyramid")

# 5 Final: decade climbing route (connected scatter)
dec=pd.read_csv(ROOT+"aggregated/everest_by_decade.csv")
dec=dec[dec.decade>=1950]
fig,ax=plt.subplots(figsize=(11.5,6.6))
x=dec.success_rate_pct.values; y=dec.death_rate_pct.values
ax.plot(x,y,color=SOFT,lw=2,ls=(0,(5,4)),zorder=1)
for xi,yi,lab,n,dn in zip(x,y,dec.decade_label,dec.climbers,dec.deaths):
    hl=lab in ("1980s","2010s")  # highlight the two endpoints
    ax.scatter(xi,yi,s=60+n/12,c=ORANGE if lab=="2010s" else BLUE,edgecolors=BG,linewidths=2,zorder=3)
    off={"1950s":(10,10),"1960s":(-4,18),"1970s":(10,12),"1980s":(14,8),"1990s":(14,8),"2000s":(-10,26),"2010s":(-20,34)}[lab]
    ax.annotate(f"{lab}\n{dn} deaths" if hl or lab in("1990s","2000s") else lab,(xi,yi),xytext=off,textcoords="offset points",
       fontsize=14 if hl else 13,fontweight="bold" if hl else "normal",color=INK)
ax.set_xlabel("Recorded summit success (% of member records)"); ax.set_ylabel("Recorded deaths (% of member records)")
ax.set_xlim(0,72); ax.set_ylim(0,5.2); ax.grid(color=GRID,lw=1); ax.set_axisbelow(True)
for s_ in ["top","right"]: ax.spines[s_].set_visible(False)
ax.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v,p:f"{v:.0f}%"))
ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v,p:f"{v:.0f}%"))
ax.text(70,4.9,"Bubble size = member records in that decade",ha="right",fontsize=12,color=SOFT)
save(fig,"route")

# 6 Waffle of little peaks: hired vs not hired
fig,axs=plt.subplots(1,2,figsize=(11,5.6))
for ax,(lab,pct) in zip(axs,[("Hired staff",72.96),("Not hired",33.99)]):
    k=round(pct)
    for i in range(100):
        r,c=divmod(i,10); filled=i<k
        tri=Polygon([(c,9-r),(c+0.45,9-r+0.8),(c+0.9,9-r)],closed=True,fc=ORANGE if filled else "#D3DAE0",ec="none")
        ax.add_patch(tri)
    ax.set_xlim(-0.2,10); ax.set_ylim(-0.3,10.9); ax.axis("off"); ax.set_aspect("equal")
    ax.text(0,10.2,f"{lab}: {pct:.0f} of every 100 summited",fontsize=16,fontweight="bold",color=INK)
save(fig,"waffle")
