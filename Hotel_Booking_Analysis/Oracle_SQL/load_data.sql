-- Run SQL*Loader from project root after schema.sql:
-- sqlldr userid=YOUR_USER@YOUR_SERVICE control=Oracle_SQL/load.ctl skip=1
SELECT COUNT(*) FROM bookings;
