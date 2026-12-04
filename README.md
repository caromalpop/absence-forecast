# Forecasting unplanned employee absences

How many backup staff might a shift planner need tomorrow? This Python project forecasts the number of additional absences for each of three fictional teams once approved leave has been counted.

![Observed and predicted absences during the test period](figures/forecast.png)

## Findings

Across 198 held-out team-days in October–December 2025, Poisson regression had a mean absolute error of **1.45 people per team-day**, compared with **1.74** for each team's historical average. That is a 16.6% reduction in average error. The average describes performance across the period. A single shift can miss by several people.

Monday's training-period unplanned absence rate was 7.6% of available staff, compared with 4.3% on Tuesdays. The simulator deliberately varies risk by weekday, month and team. This experiment measures how well a model recovers those patterns in later simulated shifts. Real staffing decisions would require evaluation against actual roster history.

## Run the notebook

From the extracted project folder, run the following in your terminal.

```sh
python -m pip install -r requirements.txt
python -m jupyter lab absence_forecast.ipynb
```

Choose **Run All Cells**. In VS Code you can also open the notebook and select the same Python environment as its kernel. Outputs are included for readers browsing on GitHub.

## Data and reproducibility

The included CSV has 1,569 rows spanning weekdays in 2024–2025. Public holidays are treated as ordinary weekdays. Each team has one row per date. Run `python generate_data.py` to rebuild the data with seed 42.

| Column | Meaning |
| --- | --- |
| date | Scheduled workday |
| team | Support, Dispatch or Warehouse |
| roster | People assigned before leave |
| approved_leave | Rostered people already booked off |
| unplanned_absences | Additional people absent among those expected at work, the prediction target |

## Extend the analysis

Calculate the test MAE for each team. Which team would you investigate first, and does your answer change when you divide its error by its average available headcount? Add your table and explain what the shift planner should take away from it.
