CREATE TABLE bookings (
 booking_id NUMBER PRIMARY KEY, hotel VARCHAR2(30), is_canceled NUMBER(1) CHECK (is_canceled IN (0,1)), lead_time NUMBER, lead_band VARCHAR2(10), arrival_month VARCHAR2(7), distribution_channel VARCHAR2(30), market_segment VARCHAR2(30), country VARCHAR2(20), deposit_type VARCHAR2(30), customer_type VARCHAR2(30), total_nights NUMBER, zero_night_flag NUMBER(1), duplicate_flag NUMBER(1), adr NUMBER, previous_cancellations NUMBER
);
