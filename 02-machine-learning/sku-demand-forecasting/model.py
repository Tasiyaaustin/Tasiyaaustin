from pathlib import Path
import pandas as pd,numpy as np,json
from sklearn.linear_model import Ridge
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error,mean_squared_error
from datetime import datetime,timedelta
P=str(Path(__file__).resolve().parent / "data") + "/"
df=pd.read_pickle(P+'raw_dataframe.pkl'); initial=len(df)
for c in ['Quantity','UnitPrice']: df[c]=pd.to_numeric(df[c],errors='coerce')
df['InvoiceDate']=pd.to_datetime(pd.to_numeric(df['InvoiceDate'],errors='coerce'),unit='D',origin='1899-12-30')
df['InvoiceNo']=df['InvoiceNo'].astype(str); df['StockCode']=df['StockCode'].astype(str)
print('source range',df.InvoiceDate.min(),df.InvoiceDate.max(),'records',len(df),'unique SKUs',df.StockCode.nunique())
counts={'raw_rows':initial,'canceled':int(df.InvoiceNo.str.startswith('C').sum()),'nonpositive_qty':int((df.Quantity<=0).sum()),'nonpositive_price':int((df.UnitPrice<=0).sum()),'nonproduct_sku':int((~df.StockCode.str.match(r'^\d{5}[A-Z]?$')).sum())}
clean=df[(~df.InvoiceNo.str.startswith('C'))&(df.Quantity>0)&(df.UnitPrice>0)&df.StockCode.str.match(r'^\d{5}[A-Z]?$')&df.InvoiceDate.notna()].copy()
counts['valid_lines']=len(clean)
clean['week']=pd.to_datetime(clean.InvoiceDate.dt.to_period('W-SUN').apply(lambda x:x.start_time))
start=pd.Timestamp('2010-12-06'); last=pd.Timestamp('2011-11-28'); cutoff=pd.Timestamp('2011-09-05')
clean=clean[(clean.week>=start)&(clean.week<=last)]
# top 100 using training only
tr=clean[clean.week<cutoff].groupby('StockCode')['InvoiceNo'].nunique().sort_values(ascending=False)
selected=tr.head(100).index.tolist()
clean=clean[clean.StockCode.isin(selected)]; weeks=pd.date_range(start,last,freq='W-MON')
weekly=clean.groupby(['StockCode','week'])['InvoiceNo'].nunique().rename('orders').reset_index()
idx=pd.MultiIndex.from_product([selected,weeks],names=['StockCode','week'])
weekly=weekly.set_index(['StockCode','week']).reindex(idx,fill_value=0).reset_index()
weekly=weekly.sort_values(['StockCode','week'])
for lag in [1,2,3,4,8]:weekly[f'lag{lag}']=weekly.groupby('StockCode').orders.shift(lag)
for n in [4,8]:weekly[f'roll{n}']=weekly.groupby('StockCode').orders.transform(lambda s:s.shift(1).rolling(n,min_periods=n).mean())
weekly['week_index']=(weekly.week-start).dt.days//7
model=weekly.dropna().copy(); features=['lag1','lag2','lag3','lag4','lag8','roll4','roll8','week_index']
train=model[model.week<cutoff].copy();test=model[model.week>=cutoff].copy()
xtr=train[features]; xte=test[features]; ytr=train.orders; yte=test.orders
linear=Ridge(alpha=10).fit(xtr,ytr)
rf=RandomForestRegressor(n_estimators=200,min_samples_leaf=3,max_features=0.8,random_state=42,n_jobs=-1).fit(xtr,ytr)
res=[]
for name,preds in [('Last-week baseline',test.lag1.values),('Ridge regression',np.maximum(0,linear.predict(xte))),('Random forest',np.maximum(0,rf.predict(xte)))]:
 mae=mean_absolute_error(yte,preds);rmse=np.sqrt(mean_squared_error(yte,preds));wape=np.sum(abs(yte-preds))/sum(yte);res.append(dict(model=name,MAE=round(mae,3),RMSE=round(rmse,3),WAPE=round(wape*100,2)))
 print(name,res[-1])
print('full weeks',len(weeks),'training rows',len(train),'test rows',len(test),'mean weekly',round(model.orders.mean(),2),'test total orders',int(sum(yte)),'selected skus',len(selected))
print('cleaning',counts)
print('importance',sorted(zip(features,rf.feature_importances_),key=lambda x:-x[1]))
weekly.to_csv(P+'weekly_sku_orders.csv',index=False)
model.to_csv(P+'modeling_panel.csv',index=False)
testout=test[['StockCode','week','orders','lag1']].copy();testout['Ridge_prediction']=np.maximum(0,linear.predict(xte));testout['RF_prediction']=np.maximum(0,rf.predict(xte));testout.to_csv(P+'holdout_predictions.csv',index=False)
summary=dict(counts=counts,source_start=str(pd.read_pickle(P+'raw_dataframe.pkl').iloc[0]['InvoiceDate']),complete_weeks=len(weeks),start=str(start.date()),end=str(last.date()),cutoff=str(cutoff.date()),n_skus=len(selected),train=len(train),test=len(test),weekly_average=round(float(model.orders.mean()),2),test_orders=int(yte.sum()),metrics=res,importance={a:round(float(b),3) for a,b in zip(features,rf.feature_importances_)},test_first=str(test.week.min().date()),test_last=str(test.week.max().date()))
open(P+'validated_results.json','w').write(json.dumps(summary,indent=2))
