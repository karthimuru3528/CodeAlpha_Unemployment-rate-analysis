"""Unemployment in India - cleaning, Covid impact, seasonality, regional analysis."""
import sys, json
import pandas as pd, numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy import stats

D, OUT = sys.argv[1], sys.argv[2]
UR, EMP, LPR = "unemp", "employed", "lpr"
plt.rcParams.update({"figure.dpi":130,"axes.spines.top":False,"axes.spines.right":False,
                     "axes.grid":True,"grid.alpha":.25,"font.size":10,"axes.titleweight":"bold"})
C = {"main":"#2a6fbb","alert":"#d1495b","grey":"#8d99ae","green":"#3a9d6e","amber":"#e9a23b"}

def load(path):
    d = pd.read_csv(path, encoding="utf-8-sig"); d.columns = d.columns.str.strip()
    d = d.dropna(how="all")
    for c in d.select_dtypes(include=["object","string"]): d[c] = d[c].str.strip()
    d["Date"] = pd.to_datetime(d["Date"], dayfirst=True)
    return d.rename(columns={"Estimated Unemployment Rate (%)":UR,"Estimated Employed":EMP,
                             "Estimated Labour Participation Rate (%)":LPR})

a = load(f"{D}/Unemployment in India.csv")
b = load(f"{D}/Unemployment_Rate_upto_11_2020.csv")
b = b.rename(columns={"Region":"State","Region.1":"Zone"})
a = a.rename(columns={"Region":"State"}).drop(columns="Frequency")
b = b.drop(columns="Frequency")
a = a.drop_duplicates(); b = b.drop_duplicates()
assert a[UR].between(0,100).all() and b[UR].between(0,100).all()
a["Month"] = a.Date.dt.to_period("M"); b["Month"] = b.Date.dt.to_period("M")
log = {"A_rows":len(a),"B_rows":len(b),"A_states":a.State.nunique(),"B_states":b.State.nunique()}

# ---- Combined national-ish series: employed-weighted mean of states (B), and A (rural+urban)
def wmean(g): return np.average(g[UR], weights=g[EMP])
nat_a = a.groupby("Month").apply(wmean, include_groups=False)
nat_b = b.groupby("Month").apply(wmean, include_groups=False)
log["overlap_Jan_Jun2020_A_vs_B"] = {str(m): [round(nat_a[m],2), round(nat_b[m],2)]
                                      for m in nat_b.index if m in nat_a.index}
# Use A for May19-Dec19, B for 2020 (state-level, incl. Jul-Oct)
nat = pd.concat([nat_a[nat_a.index < pd.Period("2020-01")], nat_b]).sort_index()
nat.index = nat.index.to_timestamp()
nat.to_csv(f"{OUT}/national_monthly_unemployment.csv", header=["unemployment_rate_pct"])

# ---- Covid phases
def phase(m):
    if m < pd.Timestamp("2020-03-01"): return "Pre-Covid"
    if m == pd.Timestamp("2020-03-01"): return "Onset (Mar)"
    if m <= pd.Timestamp("2020-05-31"): return "Lockdown (Apr-May)"
    return "Recovery (Jun-Oct)"
ph = nat.groupby(nat.index.map(phase)).mean().round(2)
log["national_phase_means"] = ph.to_dict()
log["national_series"] = {k.strftime("%Y-%m"):round(v,2) for k,v in nat.items()}
pre = nat[nat.index < "2020-03-01"]
log["pre_mean"] = round(pre.mean(),2); log["pre_std"] = round(pre.std(),2)
log["peak"] = [nat.idxmax().strftime("%Y-%m"), round(nat.max(),2)]
log["zscore_apr"] = round((nat["2020-04-01"]-pre.mean())/pre.std(),1)

# ---- State level Covid shock (B): Jan-Feb avg vs Apr, May, Oct
bs = b.pivot_table(index="State", columns="Month", values=UR)
base = bs[[pd.Period("2020-01"),pd.Period("2020-02")]].mean(axis=1)
shock = pd.DataFrame({"baseline_JanFeb":base,"Apr":bs[pd.Period("2020-04")],
                      "May":bs[pd.Period("2020-05")],"Oct":bs[pd.Period("2020-10")]})
win = bs[[pd.Period(f"2020-0{m}") for m in (3,4,5,6)]]
shock["peak"] = win.max(axis=1); shock["peak_month"] = win.idxmax(axis=1).astype(str)
shock["rise_pp"] = shock["peak"]-shock["baseline_JanFeb"]
shock["Oct_vs_base_pp"] = shock["Oct"]-shock["baseline_JanFeb"]
shock = shock.round(2).sort_values("rise_pp", ascending=False)
shock.to_csv(f"{OUT}/state_covid_shock.csv")
log["top5_rise"] = shock.rise_pp.head(5).to_dict(); log["bottom5_rise"] = shock.rise_pp.dropna().tail(5).to_dict()
log["peak_month_counts"] = shock.peak_month.value_counts().to_dict()
log["median_peak"]=round(shock.peak.median(),1); log["median_base"]=round(shock.baseline_JanFeb.median(),1)
log["top5_peak"] = shock.peak.sort_values(ascending=False).head(5).to_dict()
log["states_Oct_above_base_by_2pp"] = int((shock.Oct_vs_base_pp>2).sum())
log["states_total"] = len(shock)

# zone
zone = b.groupby(["Zone","Month"]).apply(wmean, include_groups=False).unstack(0)
log["zone_apr"] = zone.loc[pd.Period("2020-04")].round(1).to_dict()
log["zone_oct"] = zone.loc[pd.Period("2020-10")].round(1).to_dict()
log["zone_jan"] = zone.loc[pd.Period("2020-01")].round(1).to_dict()

# ---- Rural vs urban (A)
ru = a.groupby(["Month","Area"]).apply(wmean, include_groups=False).unstack()
ru.index = ru.index.to_timestamp()
log["rural_urban"] = {k.strftime("%Y-%m"):v for k,v in ru.round(2).to_dict("index").items()}
ru_pre = ru[ru.index<"2020-03-01"].mean().round(2).to_dict(); log["ru_pre"]=ru_pre
log["ru_apr"] = ru.loc["2020-04-01"].round(2).to_dict(); log["ru_may"]=ru.loc["2020-05-01"].round(2).to_dict()
log["ru_jun"] = ru.loc["2020-06-01"].round(2).to_dict()
# Labour participation + employed
lpr = a.groupby("Month").apply(lambda g: np.average(g[LPR],weights=g[EMP]), include_groups=False)
lpr.index = lpr.index.to_timestamp(); log["lpr"] = lpr.round(1).to_dict() and {k.strftime("%Y-%m"):round(v,1) for k,v in lpr.items()}
emp = a.groupby("Month")[EMP].sum(); emp.index = emp.index.to_timestamp()
log["employed_sum_m"] = {k.strftime("%Y-%m"):round(v/1e6,1) for k,v in emp.items()}
# complete months only for employed sum comparability: use states present in both Feb and Apr
t = a.pivot_table(index=["State","Area"],columns="Month",values=EMP)
cols=[pd.Period("2020-02"),pd.Period("2020-04")]; tt=t[cols].dropna()
log["employed_feb_to_apr_pct"] = round((tt[cols[1]].sum()/tt[cols[0]].sum()-1)*100,1)
log["employed_feb_apr_n"] = len(tt)
# Welch test: pre vs lockdown state-level (B)
bpre = b[b.Month<=pd.Period("2020-02")][UR]; blk = b[b.Month.isin([pd.Period("2020-04"),pd.Period("2020-05")])][UR]
tt_ = stats.ttest_ind(blk,bpre,equal_var=False); log["welch"]={"pre_mean":round(bpre.mean(),2),"lock_mean":round(blk.mean(),2),"t":round(tt_.statistic,1),"p":float(tt_.pvalue)}

# ---- Seasonality (only 2019 vs pre-covid 2020 available; 12 months of pre-covid: May19-Feb20)
sa = a[a.Month<=pd.Period("2020-02")].groupby("Month").apply(wmean, include_groups=False)
sa.index = sa.index.to_timestamp()
log["pre_covid_A_series"] = {k.strftime("%Y-%m"):round(v,2) for k,v in sa.items()}
# Month-of-year deviation from each state's own mean (A, pre-covid) -> seasonal index
ap = a[a.Month<=pd.Period("2020-02")].copy()
ap["dev"] = ap[UR]-ap.groupby(["State","Area"])[UR].transform("mean")
seas = ap.groupby(ap.Date.dt.month)["dev"].mean().round(2)
log["seasonal_dev"] = seas.to_dict()
# Seasonality by area
seas_area = ap.groupby([ap.Date.dt.month,"Area"])["dev"].mean().unstack().round(2)
log["seasonal_dev_area"] = seas_area.to_dict("index")
# Is month effect significant? one-way ANOVA across months on deviations
groups=[g["dev"].values for _,g in ap.groupby(ap.Date.dt.month)]
f=stats.f_oneway(*groups); log["anova_month"]={"F":round(f.statistic,2),"p":round(float(f.pvalue),3)}
# state volatility pre-covid
vol = ap.groupby("State")[UR].agg(["mean","std"]).round(2).sort_values("mean",ascending=False)
vol.to_csv(f"{OUT}/state_precovid_levels.csv")
log["pre_covid_highest"] = vol["mean"].head(5).to_dict(); log["pre_covid_lowest"]=vol["mean"].tail(5).to_dict()

# ---- Correlation: LPR vs UR (state-month, B)
log["corr_ur_lpr_B"] = round(b[[UR,LPR]].corr().iloc[0,1],2)
log["corr_ur_lpr_A"] = round(a[[UR,LPR]].corr().iloc[0,1],2)

# ================= CHARTS =================
def save(fig,name): fig.tight_layout(); fig.savefig(f"{OUT}/charts/{name}.png",dpi=160); plt.close(fig)

# 1 national trend
fig,ax=plt.subplots(figsize=(9,4.2))
ax.plot(nat.index,nat.values,color=C["main"],lw=2.4,marker="o",ms=4)
ax.axvspan(pd.Timestamp("2020-03-25"),pd.Timestamp("2020-05-31"),color=C["alert"],alpha=.12,label="Nationwide lockdown (25 Mar onward)")
pk=nat.idxmax(); ax.annotate(f"Peak {nat.max():.1f}%\n(Apr 2020)",(pk,nat.max()),xytext=(12,-4),textcoords="offset points",color=C["alert"],fontweight="bold")
ax.axhline(pre.mean(),color=C["grey"],ls="--",lw=1); ax.text(nat.index[0],pre.mean()+.6,f"Pre-Covid avg {pre.mean():.1f}%",color=C["grey"],fontsize=9)
ax.set_ylabel("Unemployment rate (%)"); ax.set_title("India's unemployment rate roughly tripled during the Covid lockdown")
ax.legend(frameon=False,loc="upper left",bbox_to_anchor=(0,.88)); save(fig,"01_national_trend")

# 2 rural vs urban
fig,ax=plt.subplots(figsize=(9,4.2))
ax.plot(ru.index,ru["Urban"],color=C["alert"],lw=2.2,marker="o",ms=4,label="Urban")
ax.plot(ru.index,ru["Rural"],color=C["green"],lw=2.2,marker="s",ms=4,label="Rural")
ax.set_ylabel("Unemployment rate (%)"); ax.set_title("Urban areas were hit harder and stayed higher than rural"); ax.legend(frameon=False); save(fig,"02_rural_vs_urban")

# 3 state bars: baseline vs April peak
s=shock.dropna(subset=["baseline_JanFeb"]).sort_values("peak")
fig,ax=plt.subplots(figsize=(8,8))
y=np.arange(len(s)); ax.barh(y,s.peak,color=C["alert"],alpha=.85,label="Peak, Mar-Jun 2020"); ax.barh(y,s.baseline_JanFeb,color=C["main"],label="Jan-Feb 2020 baseline")
ax.set_yticks(y); ax.set_yticklabels(s.index,fontsize=8.5); ax.set_xlabel("Unemployment rate (%)"); ax.set_title("State unemployment: Jan-Feb baseline vs Covid peak"); ax.legend(frameon=False,loc="lower right"); save(fig,"03_state_baseline_vs_peak")

# 4 heatmap
hm=bs.loc[shock.sort_values("peak",ascending=False).index]; hm.columns=[p.strftime("%b") for p in hm.columns]
fig,ax=plt.subplots(figsize=(9,8)); im=ax.imshow(hm.values,aspect="auto",cmap="YlOrRd")
ax.set_xticks(range(hm.shape[1])); ax.set_xticklabels(hm.columns); ax.set_yticks(range(hm.shape[0])); ax.set_yticklabels(hm.index,fontsize=8.5); ax.grid(False)
for i in range(hm.shape[0]):
    for j in range(hm.shape[1]):
        v=hm.values[i,j]
        if np.isnan(v): continue
        ax.text(j,i,f"{v:.0f}",ha="center",va="center",fontsize=7,color="white" if v>28 else "black")
fig.colorbar(im,ax=ax,label="Unemployment rate (%)",shrink=.7); ax.set_title("Monthly unemployment by state, 2020"); save(fig,"04_state_heatmap_2020")

# 5 zones
fig,ax=plt.subplots(figsize=(9,4.2)); zone.index=zone.index.to_timestamp()
for z,col in zip(zone.columns,[C["main"],C["alert"],C["green"],C["amber"],C["grey"]]): ax.plot(zone.index,zone[z],lw=2.2,marker="o",ms=3.5,label=z,color=col)
ax.set_ylabel("Unemployment rate (%)"); ax.set_title("Regional unemployment, 2020 (employed-weighted)"); ax.legend(frameon=False,ncol=3); save(fig,"05_regional_zones")

# 6 seasonality
fig,axs=plt.subplots(1,2,figsize=(10,4)); 
mn=["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
axs[0].bar([mn[m-1] for m in seas.index],seas.values,color=[C["alert"] if v>0 else C["main"] for v in seas.values]); axs[0].axhline(0,color="k",lw=.6)
axs[0].set_title("Seasonal deviation (pre-Covid)"); axs[0].set_ylabel("pp vs state-area mean"); axs[0].tick_params(axis="x",rotation=45)
axs[1].plot(sa.index,sa.values,color=C["main"],lw=2.2,marker="o"); axs[1].set_title("Pre-Covid national rate, May 2019-Feb 2020"); axs[1].tick_params(axis="x",rotation=45)
save(fig,"06_seasonality")

# 7 LPR vs UR
fig,ax=plt.subplots(figsize=(9,4.2)); ax2=ax.twinx(); ax2.grid(False)
ax.plot(nat.index,nat.values,color=C["alert"],lw=2.2,label="Unemployment rate"); ax2.plot(lpr.index,lpr.values,color=C["main"],lw=2.2,ls="--",label="Labour participation")
ax.set_ylabel("Unemployment rate (%)",color=C["alert"]); ax2.set_ylabel("Labour participation (%)",color=C["main"]); ax.set_title("Unemployment spiked as labour participation fell")
ax2.spines["right"].set_visible(True); save(fig,"07_unemployment_vs_participation")

json.dump(log,open(f"{OUT}/results.json","w"),indent=1,default=str)
print(json.dumps({k:v for k,v in log.items() if k not in("national_series","rural_urban","pre_covid_A_series")},indent=1,default=str))
