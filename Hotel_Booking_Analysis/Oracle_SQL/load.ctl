LOAD DATA
INFILE 'Dataset/cleaned_bookings.csv'
APPEND INTO TABLE bookings
FIELDS TERMINATED BY ',' OPTIONALLY ENCLOSED BY '"'
TRAILING NULLCOLS
(booking_id INTEGER EXTERNAL, hotel, is_canceled INTEGER EXTERNAL, lead_time INTEGER EXTERNAL, lead_band, arrival_month, distribution_channel, market_segment, country, deposit_type, customer_type, total_nights INTEGER EXTERNAL, zero_night_flag INTEGER EXTERNAL, duplicate_flag INTEGER EXTERNAL, adr DECIMAL EXTERNAL, previous_cancellations INTEGER EXTERNAL)
