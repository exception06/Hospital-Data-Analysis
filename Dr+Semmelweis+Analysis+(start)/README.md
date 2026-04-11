# Dr. Semmelweis Handwashing Discovery — Data Analysis

![Vienna Hospital](https://i.imgur.com/gugIA5r.png)

## Overview

A data-driven investigation into Dr. Ignaz Semmelweis's 1847 discovery that mandatory handwashing dramatically reduced maternal mortality in the Vienna General Hospital.

Using historical hospital records spanning 1841–1849, this project applies **exploratory data analysis**, **time series visualisation**, and **statistical hypothesis testing** to quantify the impact of one of medicine's most important public health interventions.

---

## Key Findings

| Metric | Value |
|---|---|
| Overall mortality rate (Clinic 1, 1841–1846) | ~10% |
| Avg. monthly death rate — before handwashing | ~10.5% |
| Avg. monthly death rate — after handwashing | ~2.2% |
| Relative reduction in deaths | ~79% |
| t-test p-value | < 0.000001 |

The difference is **statistically significant at p < 0.01**, confirming the effect is not due to chance.

---

## Project Structure

```
├── Dr_Semmelweis_Handwashing_Analysis.ipynb   # Main analysis notebook
├── app.py                                      # Streamlit interactive dashboard
├── annual_deaths_by_clinic.csv                 # Yearly data split by clinic
├── monthly_deaths.csv                          # Monthly birth/death records
└── README.md
```

---

## Running the Notebook

```bash
# Install dependencies
pip install pandas numpy matplotlib seaborn plotly scipy

# Launch Jupyter
jupyter notebook Dr_Semmelweis_Handwashing_Analysis.ipynb
```

---

## Running the Streamlit App

```bash
pip install streamlit pandas matplotlib scikit-learn

streamlit run app.py
```

The app provides:
- Interactive death rate chart (before vs after handwashing)
- Before/after average comparison
- Linear regression model with a day-slider for prediction

---

## Dataset

| File | Description |
|---|---|
| `annual_deaths_by_clinic.csv` | Yearly births and deaths for Clinic 1 and Clinic 2 (1841–1846) |
| `monthly_deaths.csv` | Monthly births and deaths for Clinic 1 (1841–1849) |

Data digitised from Semmelweis's 1861 publication: *Die Ätiologie, der Begriff und die Prophylaxis des Kindbettfiebers.*

---

## Methods

1. **Data Cleaning** — Checked for nulls, duplicates, and correct date parsing.
2. **Descriptive Statistics** — Summarised birth/death distributions across clinics and time.
3. **Time Series Visualisation** — Twin-axis matplotlib charts with locators; plotly line charts for clinic comparison.
4. **Death Rate Computation** — Monthly and annual death rates as percentages.
5. **Rolling Average** — 6-month rolling mean to smooth pre-intervention trend.
6. **Distribution Analysis** — Box plots, overlapping histograms, and KDE plots.
7. **Hypothesis Testing** — Welch's independent-samples t-test (α = 0.01).

---

## Historical Context

Semmelweis's work predated Louis Pasteur and Joseph Lister by over a decade. Despite compelling evidence, his ideas were largely rejected by the medical establishment during his lifetime. He died in 1865 — ironically from an infection — and was posthumously recognised as a pioneer of antiseptic technique and infection control.

---

## References

- Semmelweis, I. (1861). *Die Ätiologie, der Begriff und die Prophylaxis des Kindbettfiebers.*  
  [Original German text](http://www.deutschestextarchiv.de/book/show/semmelweis_kindbettfieber_1861) | [English translation](http://graphics8.nytimes.com/images/blogs/freakonomics/pdf/the%20etiology,%20concept%20and%20prophylaxis%20of%20childbed%20fever.pdf)
- Wikipedia — [Ignaz Semmelweis](https://en.wikipedia.org/wiki/Ignaz_Semmelweis)
- Wikipedia — [Maternal death](https://en.wikipedia.org/wiki/Maternal_death)
