# Power BI Desktop: dashboard build
1. Get Data > Text/CSV > Dataset/cleaned_bookings.csv. Rename table Bookings. Set is_canceled, booking_id and lead_time to whole number; adr to decimal.
2. Add measures (one at a time):
```
Total Bookings = COUNTROWS(Bookings)
Cancelled Bookings = SUM(Bookings[is_canceled])
Cancellation Rate = DIVIDE([Cancelled Bookings], [Total Bookings], 0)
Non Cancelled = [Total Bookings] - [Cancelled Bookings]
Average Lead Time = AVERAGE(Bookings[lead_time])
```
Format Cancellation Rate as percentage. Add cards for first four measures.
3. Line chart: arrival_month on X, Cancellation Rate on Y. Bar charts: distribution_channel and lead_band on axis, Cancellation Rate on values. Sort lead bands manually or create sort column with SWITCH.
4. Add slicers: hotel, arrival_month, deposit_type, distribution_channel. Add matrix with deposit_type and lead_band, values Total Bookings and Cancellation Rate.
5. Drill-down: create calculated column Arrival Date = DATE(VALUE(LEFT(Bookings[arrival_month],4)),VALUE(RIGHT(Bookings[arrival_month],2)),1). Use date hierarchy Year > Quarter > Month in line chart; enable drill-down.
6. Validate unfiltered totals 119390 / 44224 / 37.04%. Save as Hotel_Booking_Dashboard.pbix.
