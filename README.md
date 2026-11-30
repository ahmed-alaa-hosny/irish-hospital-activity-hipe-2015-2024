# Irish hospital activity 2015 to 2024: who is driving the rise since 2019?

Independent portfolio learning exercise on public data. Not employer work. No personal or patient data.

**Summary.** Hospital discharges in Ireland (inpatients and day cases) fell 15.3% in 2020, then passed the 2019 level in 2023 and reached 1,959,166 in 2024, 10.6% above 2019. Discharges of people aged 75 and over rose much faster: 24.8% above 2019, so their share of all discharges went from 19.0% to 21.5%.

![Chart](hospital_activity_chart.png)

## Question
After the 2020 fall, which parts of hospital activity grew fastest, and does the age mix of discharges show something the totals hide?

## Source
Four CSO PxStat tables built from the Hospital In-Patient Enquiry (HIPE, Healthcare Pricing Office), all downloaded as CSV from `https://ws.cso.ie/public/api.restful/PxStat.Data.Cube_API.ReadDataset/<TABLE>/CSV/1.0/en`:
- HIPE01 discharges by admission type (elective, emergency, maternity)
- HIPE02 discharges by sex and 5-year age group
- HIPE03 inpatient and day case discharges
- HIPE04 inpatient discharges, same day or overnight

The four files are stored unchanged. Years 2015 to 2024.

## What the script does (`hipe_activity_analysis.py`)
1. Runs five reconciliation checks, all with a maximum gap of 0: admission types sum to the total; HIPE01 total equals HIPE03 total; inpatient plus day case equals the total; HIPE04 equals the HIPE03 inpatient count; the 19 age groups sum to the total.
2. Builds `hospital_activity_by_year.csv` with counts and shares (day case, emergency, aged 75+, aged 65+).
3. Draws two panels: discharges by admission type, and activity indexed to 2019 = 100.

## Results
| Change 2019 to 2024 | |
|---|---|
| All discharges | +10.6% |
| Inpatients | +7.7% |
| Day cases | +12.3% |
| Emergency admissions | +12.9% |
| Aged 75 and over | +24.8% |

- Day cases were 63.3% of discharges in 2019 and 64.2% in 2024. Emergency admissions were 25.3% in 2019 and 25.8% in 2024.
- Inpatient discharges (700,599) reached their highest level in the series in 2024.
- The age mix is the clearest change: 75+ discharges went from 336,832 to 420,464, while the all-ages total rose by 188,144.

## Limits
- Discharges, not patients. One person discharged three times counts three times, and the tables cannot separate repeat admissions.
- The tables count activity. They say nothing about need, waiting time, bed days or cost, and show no cause for the rise.
- The age comparison uses counts, not rates. Ireland's population aged 75+ also grew, and this project does not include population data, so it does not show that older people are admitted more often.
- Day cases include scheduled procedures of very different size. HIPE covers publicly funded acute hospitals; check the HPO data quality statement before comparing to other sources.

## Run
`python hipe_activity_analysis.py` (Python 3, pandas, matplotlib). Missing CSVs are downloaded.

The chart above is drawn by `make_dark_chart.py` with the shared dark theme in `theme.py` (`python make_dark_chart.py`).
