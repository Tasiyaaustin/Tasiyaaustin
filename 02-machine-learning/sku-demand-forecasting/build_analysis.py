from pathlib import Path
DATA = Path(__file__).resolve().parent / "data"
DATA.mkdir(exist_ok=True)
from zipfile import ZipFile
from lxml import etree
from datetime import datetime,timedelta
import numpy as np,pandas as pd
p=DATA / "Online Retail.xlsx"
with ZipFile(p) as z:
 root=etree.fromstring(z.read('xl/sharedStrings.xml')); ss=[''.join(n.itertext()) for n in root.findall('{*}si')]
 values=[]
 with z.open('xl/worksheets/sheet1.xml') as f:
  for _,el in etree.iterparse(f,events=('end',),tag='{*}row'):
   row=[None]*8
   for c in el.findall('{*}c'):
    ref=c.get('r',''); col=''.join(ch for ch in ref if ch.isalpha()); idx=0
    for ch in col: idx=idx*26+ord(ch)-64
    idx-=1
    if 0<=idx<8:
     v=c.findtext('{*}v'); row[idx]=ss[int(v)] if c.get('t')=='s' and v else v
   if any(x is not None for x in row): values.append(row)
   el.clear()
print('extracted',len(values),flush=True)
df=pd.DataFrame(values[1:],columns=values[0]);print(df.head(),flush=True)
df.to_pickle(DATA / "raw_dataframe.pkl")
