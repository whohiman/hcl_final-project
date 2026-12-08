from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1]
raw=pd.read_csv(ROOT/'Dataset/hotel_bookings.csv')
d=raw.copy()
quality={'Raw rows':len(d),'Exact duplicate rows flagged':int(d.duplicated().sum()),'Missing country':int(d.country.isna().sum()),'Zero-night stays':int((d.stays_in_weekend_nights+d.stays_in_week_nights==0).sum())}
# No booking ID: identical records may be legitimate separate bookings. Retain and flag.
d['duplicate_flag']=d.duplicated().astype(int)
d['country']=d.country.fillna('Unknown'); d['children']=d.children.fillna(0)
d['total_nights']=d.stays_in_weekend_nights+d.stays_in_week_nights
d['zero_night_flag']=(d.total_nights==0).astype(int)
d['arrival_month']=pd.to_datetime(d.arrival_date_year.astype(str)+'-'+d.arrival_date_month+'-01',format='%Y-%B-%d').dt.strftime('%Y-%m')
d['lead_band']=pd.cut(d.lead_time,[-1,7,30,90,180,float('inf')],labels=['0-7','8-30','31-90','91-180','181+']).astype(str)
d['booking_id']=np.arange(1,len(d)+1)
cols=['booking_id','hotel','is_canceled','lead_time','arrival_month','distribution_channel','market_segment','country','deposit_type','customer_type','total_nights','zero_night_flag','duplicate_flag','adr','previous_cancellations']
cols.insert(4,'lead_band'); d=d[cols]
assert d.booking_id.is_unique and d.is_canceled.isin([0,1]).all() and d.country.notna().all() and d.lead_band.notna().all()
d.to_csv(ROOT/'Dataset/cleaned_bookings.csv',index=False)
for col in ['arrival_month','distribution_channel','lead_band','deposit_type','hotel']:
 t=d.groupby(col,observed=True).is_canceled.agg(bookings='size',cancellations='sum',rate='mean').reset_index(); t.to_csv(ROOT/f'Dataset/by_{col}.csv',index=False)
 if col in ['arrival_month','distribution_channel','lead_band']:
  ax=t.plot(x=col,y='rate',kind='line' if col=='arrival_month' else 'bar',legend=False,figsize=(9,3.6),color='#176b87'); ax.set_ylabel('Cancellation rate'); ax.yaxis.set_major_formatter(plt.matplotlib.ticker.PercentFormatter(1)); ax.set_ylim(0,1); plt.tight_layout(); plt.savefig(ROOT/f'Documentation/{col}.png',dpi=150); plt.close()
quality.update({'Clean rows':len(d),'Canceled':int(d.is_canceled.sum()),'Cancellation rate':float(d.is_canceled.mean()),'Rate excluding flagged duplicates':float(d.loc[d.duplicate_flag==0,'is_canceled'].mean()),'Rate excluding zero nights':float(d.loc[d.zero_night_flag==0,'is_canceled'].mean())})
import json
(ROOT/'Documentation/quality.json').write_text(json.dumps(quality,indent=2))
print(quality)
print(d.groupby(['lead_band','deposit_type']).is_canceled.agg(['size','mean']).sort_values('mean',ascending=False).head(10))
