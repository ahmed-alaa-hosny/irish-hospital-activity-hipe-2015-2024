"""Acute hospital discharges in Ireland 2015-2024 (HIPE tables on CSO PxStat).
Independent learning exercise on public data. Run: python hipe_activity_analysis.py"""
import os, urllib.request, pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
NAVY, MID, LIGHT, GREY = "#0B1F3A", "#5B7DB1", "#A9BEDC", "#D5DFEC"
B = "https://ws.cso.ie/public/api.restful/PxStat.Data.Cube_API.ReadDataset/%s/CSV/1.0/en"
for t in ["HIPE01", "HIPE02", "HIPE03", "HIPE04"]:
    if not os.path.exists(t + ".csv"): urllib.request.urlretrieve(B % t, t + ".csv")
r = lambda t: pd.read_csv(t + ".csv", encoding="utf-8-sig")
h1, h2, h3, h4 = r("HIPE01"), r("HIPE02"), r("HIPE03"), r("HIPE04")
adm = h1.pivot_table(index="Year", columns="Admission Type", values="VALUE")
ipd = h3.pivot_table(index="Year", columns="Inpatient/ Daycase", values="VALUE")
ovn = h4.pivot_table(index="Year", columns="Discharge Type", values="VALUE")
age = h2[h2.Sex == "Both sexes"].pivot_table(index="Year", columns="Age Group", values="VALUE")
# Checks
tot = adm["All hospital admissions"]
print("1 admission types sum to total, max gap:", (adm[["Elective admission", "Emergency admission", "Maternity admission"]].sum(axis=1) - tot).abs().max())
print("2 HIPE01 total vs HIPE03 total, max gap:", (tot - ipd["All inpatient and daycases"]).abs().max())
print("3 inpatient + daycase = total, max gap:", (ipd["Inpatient"] + ipd["Daycases"] - ipd["All inpatient and daycases"]).abs().max())
print("4 HIPE04 inpatient total vs HIPE03 inpatient, max gap:", (ovn["All discharges"] - ipd["Inpatient"]).abs().max())
print("5 age groups sum vs total, max gap:", (age.sum(axis=1) - tot).abs().max())
old = ["75 - 79 years", "80 - 84 years", "85 - 89 years", "90 years and over"]
o65 = old + ["65 - 69 years", "70 - 74 years"]
out = pd.DataFrame({"all_discharges": tot, "inpatient": ipd["Inpatient"], "day_case": ipd["Daycases"],
    "elective": adm["Elective admission"], "emergency": adm["Emergency admission"], "maternity": adm["Maternity admission"],
    "same_day_inpatient": ovn["Discharge - Same day"], "aged_75_plus": age[old].sum(axis=1), "aged_65_plus": age[o65].sum(axis=1)})
out["day_case_share_pct"] = (100 * out.day_case / out.all_discharges).round(1)
out["emergency_share_pct"] = (100 * out.emergency / out.all_discharges).round(1)
out["aged_75_plus_share_pct"] = (100 * out.aged_75_plus / out.all_discharges).round(1)
out.to_csv("hospital_activity_by_year.csv"); print(out.T.to_string())
chg = (100 * (out.loc[2024] / out.loc[2019] - 1)).round(1)
print("Change 2019 to 2024 (%):"); print(chg[["all_discharges", "inpatient", "day_case", "emergency", "aged_75_plus"]])
print("2020 vs 2019 total (%):", round(100 * (tot[2020] / tot[2019] - 1), 1))
plt.rcParams.update({"font.family": "DejaVu Sans", "axes.edgecolor": NAVY, "axes.labelcolor": NAVY, "text.color": NAVY, "xtick.color": NAVY, "ytick.color": NAVY})
fig, ax = plt.subplots(1, 2, figsize=(13, 5.4))
yrs = out.index.astype(str); bot = pd.Series(0.0, index=out.index)
for col, colr, lab in [("elective", NAVY, "Elective"), ("emergency", MID, "Emergency"), ("maternity", LIGHT, "Maternity")]:
    ax[0].bar(yrs, out[col] / 1e6, bottom=bot / 1e6, color=colr, label=lab, width=.7); bot += out[col]
for i, v in enumerate(out.all_discharges): ax[0].text(i, v / 1e6 + .03, f"{v/1e6:.2f}m", ha="center", fontsize=9.5)
ax[0].set_ylim(0, 2.25); ax[0].set_ylabel("Discharges (millions)"); ax[0].legend(frameon=False, ncol=3, loc="upper left", fontsize=10)
ax[0].set_title("Hospital discharges by admission type", loc="left", fontsize=12.5, fontweight="bold")
ax[0].tick_params(axis="x", labelsize=9.5, rotation=45); ax[0].spines[["top", "right"]].set_visible(False)
ix = lambda s: 100 * s / s[2019]
for s, c, l, lw in [(out.day_case, MID, "Day cases", 2.6), (out.inpatient, NAVY, "Inpatients", 2.6), (out.emergency, "#7a8aa3", "Emergency admissions", 2.0), (out.aged_75_plus, "#2E9C8F", "Aged 75+", 2.0)]:
    ax[1].plot(yrs, ix(s), color=c, lw=lw, marker="o", ms=4, label=l)
ax[1].axhline(100, color=GREY, lw=1)
for s, c, dy in [(out.day_case, MID, -1.0), (out.inpatient, NAVY, 0), (out.emergency, "#7a8aa3", 1.0), (out.aged_75_plus, "#2E9C8F", 0)]:
    ax[1].text(9.15, ix(s)[2024] + dy, f"{ix(s)[2024]:.0f}", color=c, va="center", fontsize=10, fontweight="bold")
ax[1].set_xlim(-.3, 9.8); ax[1].set_ylabel("Index, 2019 = 100"); ax[1].legend(frameon=False, fontsize=10, loc="upper left")
ax[1].set_title("Activity against 2019 (index)", loc="left", fontsize=12.5, fontweight="bold")
ax[1].tick_params(axis="x", labelsize=9.5, rotation=45); ax[1].spines[["top", "right"]].set_visible(False); ax[1].grid(axis="y", color=GREY, lw=.6)
fig.text(.01, .01, "Source: CSO PxStat tables HIPE01 to HIPE04 (Hospital In-Patient Enquiry, HPO). Independent learning exercise.", fontsize=9, color="#5a6b82")
fig.tight_layout(rect=(0, .04, 1, 1)); fig.savefig("hospital_activity_chart.png", dpi=150)
