"""Dark-theme chart for this project. Run from this folder: python make_dark_chart.py (needs theme.py)."""
import pandas as pd, theme as T
d=pd.read_csv("hospital_activity_by_year.csv").set_index("Year")
f=T.fig(); T.header(f,"Project 6  |  CSO HIPE 2015-2024","Irish hospital discharges, indexed to 2019")
ax=f.add_axes([.05,.14,.55,.62])
for c,col,lab in [("aged_75_plus",T.HI,"Aged 75+"),("all_discharges",T.ACC,"All discharges")]:
    s=100*d[c]/d.loc[2019,c]; ax.plot(s.index,s,color=col,lw=4,marker="o",ms=6)
    ax.text(2024.25,s.iloc[-1],f"{lab}\n{s.iloc[-1]:.1f}",color=col,fontsize=15,fontweight="bold",va="center")
ax.axhline(100,color=T.MUTED,lw=1,ls="--"); ax.set_xlim(2014.7,2027); ax.set_ylim(80,130)
ax.set_xticks([2015,2017,2019,2021,2023]); ax.grid(axis="x",visible=False)
T.big(f,.70,.80,"+24.8%","discharges of people aged 75+, 2024 vs 2019",T.HI)
T.big(f,.70,.46,"+10.6%","all discharges, 2024 vs 2019 (1.96m)",T.ACC)
T.footer(f,"Source: CSO HIPE tables HIPE01-04. Discharges, not patients.")
f.savefig("hospital_activity_chart.png",dpi=150)
