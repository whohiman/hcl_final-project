SELECT arrival_month, COUNT(*) AS bookings, SUM(is_canceled) AS cancellations, ROUND(100*AVG(is_canceled),4) AS cancellation_pct FROM bookings GROUP BY arrival_month ORDER BY arrival_month;

SELECT distribution_channel, COUNT(*) AS bookings, SUM(is_canceled) AS cancellations, ROUND(100*AVG(is_canceled),4) AS cancellation_pct FROM bookings GROUP BY distribution_channel ORDER BY distribution_channel;

SELECT lead_band, COUNT(*) AS bookings, SUM(is_canceled) AS cancellations, ROUND(100*AVG(is_canceled),4) AS cancellation_pct FROM bookings GROUP BY lead_band ORDER BY lead_band;

SELECT deposit_type, COUNT(*) AS bookings, SUM(is_canceled) AS cancellations, ROUND(100*AVG(is_canceled),4) AS cancellation_pct FROM bookings GROUP BY deposit_type ORDER BY deposit_type;

SELECT hotel, COUNT(*) AS bookings, SUM(is_canceled) AS cancellations, ROUND(100*AVG(is_canceled),4) AS cancellation_pct FROM bookings GROUP BY hotel ORDER BY hotel;

SELECT lead_band, deposit_type, COUNT(*) AS bookings, ROUND(100*AVG(is_canceled),4) AS cancellation_pct FROM bookings GROUP BY lead_band, deposit_type HAVING COUNT(*) >= 100 ORDER BY cancellation_pct DESC;
SELECT COUNT(*) AS bookings, SUM(is_canceled) AS cancellations, AVG(is_canceled) AS rate FROM bookings;
