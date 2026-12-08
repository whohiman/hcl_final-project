# Hotel Booking and Cancellation Analysis — Project 20
ABES BTech Data Analytics | Dataset: Hotel Booking Demand (Kaggle, jessemostipak).

## Run
`pip install pandas numpy matplotlib` then `python Python/analysis.py` from project root. Raw data and generated clean data are included. Oracle: execute schema.sql, run SQL*Loader as described in load_data.sql, then queries.sql and views.sql. Power BI: follow Power_BI/Dashboard_Setup_and_DAX.md. See Documentation for report and plots.

## Definitions
Booking = one source record; cancellation rate = canceled records / all records in the selected group. Non-canceled does not necessarily mean completed stay. Arrival month is not booking creation month. Exact duplicates and zero nights are flagged and retained because their validity cannot be established. Findings are descriptive, not causal or validated predictions.

## Submission steps
Create native PBIX in Power BI Desktop, run Oracle scripts in your own Oracle environment, upload this project to GitHub, and record a demo. Python was executed; Oracle and Power BI were not available for runtime testing.
