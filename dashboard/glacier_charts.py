import numpy as np
import pandas as pd
import plotly.graph_objects as go
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
BLUE='#0072B2'; INK='#163D56'; ICE='#DCEEF8'; GRAY='#475569'
# Representative geographic points for the ten most represented citizenship labels, not origins or routes.
POINTS={'Nepal':(28.4,84.1),'USA':(39,-98),'UK':(54,-2),'China':(35,104),'India':(22,79),'Japan':(36,138),'South Korea':(36,128),'Spain':(40,-4),'France':(46,2),'Russia':(60,90)}
def geography(d):
    t=d.nlargest(10,'member_records')[['citizenship','member_records']].copy(); assert set(t.citizenship)<=POINTS.keys()
    t['lat']=t.citizenship.map(lambda x:POINTS[x][0]);t['lon']=t.citizenship.map(lambda x:POINTS[x][1]);return t

def map_chart(t):
    p=go.Figure(go.Scattergeo(lat=t.lat,lon=t.lon,text=t.citizenship,customdata=t.member_records,mode='markers',marker=dict(size=t.member_records,sizemode='area',sizeref=2*t.member_records.max()/44**2,sizemin=4,color=BLUE,opacity=.75,line=dict(color=INK,width=1)),hovertemplate='%{text}<br>%{customdata:,} member records<extra></extra>'))
    p.update_geos(projection_type='natural earth',showland=True,landcolor=ICE,showocean=True,oceancolor='white',showcountries=True,countrycolor='#B4C9D5',showcoastlines=True,coastlinecolor='#A0B8C8',showframe=False);return p

def trajectory(t):
    t=t.query('decade >= 1980').copy();p=go.Figure(go.Scatter(x=t.summits_pct,y=t.deaths_pct,mode='lines+markers+text',text=t.decade.astype(str)+'s',textposition=['top right','top right','bottom left','top right'],marker=dict(size=12,color=BLUE),line=dict(color=BLUE),customdata=t[['n','deaths']],hovertemplate='%{text}<br>Success %{x:.2f}%<br>Death proportion %{y:.2f}%<br>Records %{customdata[0]:,}<br>Deaths %{customdata[1]}<extra></extra>'));p.update_xaxes(title='Recorded summit success (%)',range=[0,75]);p.update_yaxes(title='Recorded death proportion (%)',range=[0,3.5]);return p

def waterfall(t):
    t=t.copy();t['change']=t.n.diff().fillna(t.n);labels=list(t.step)+['Retained'];p=go.Figure(go.Waterfall(x=labels,y=list(t.change)+[0],measure=['absolute']+['relative']*(len(t)-1)+['total'],text=[f'{v:+,}' if i else f'{v:,}' for i,v in enumerate(t.change.astype(int))]+[f'{t.n.iloc[-1]:,}'],textposition='outside',decreasing={'marker':{'color':'#80B9D8'}},increasing={'marker':{'color':BLUE}},totals={'marker':{'color':BLUE}},connector={'line':{'color':GRAY}}));p.update_yaxes(title='Member records',range=[0,25000]);return p

def year_grid(d):
    t=pd.DataFrame({'year':range(1920,2020)}).merge(d[['year','member_records','success_pct']],how='left');t['decade']=t.year//10*10;t['digit']=t.year%10;t['shown']=t.success_pct.where(t.member_records>=30);t['status']=np.where(t.member_records.isna(),'No records',np.where(t.member_records<30,'n < 30','Reported'));return t

def heatmap(t):
    z=t.shown.to_numpy().reshape(10,10);status=t.status.to_numpy().reshape(10,10);n=t.member_records.to_numpy().reshape(10,10);p=go.Figure(go.Heatmap(z=z,x=list(range(10)),y=list(range(1920,2020,10)),zmin=0,zmax=100,colorscale=[[0,'#DCEEF8'],[1,'#0072B2']],customdata=n,hovertemplate='Decade %{y}, year digit %{x}<br>Success %{z:.1f}%<br>Records %{customdata}<extra></extra>',colorbar=dict(title='Success %'),xgap=3,ygap=3));
    for label,symbol in [('No records','x'),('n < 30','circle-open')]:
        q=t[t.status==label];p.add_scatter(x=q.digit,y=q.decade,mode='markers',name=label,marker=dict(symbol=symbol,color=GRAY,size=8),text=q.year,hovertemplate='%{text}<br>'+label+'<extra></extra>')
    p.update_yaxes(autorange='reversed',dtick=10,title='Decade');p.update_xaxes(dtick=1,title='Year within decade');return p

def odds(t):
    p=go.Figure(go.Scatter(x=t.odds_ratio,y=t.stage,mode='lines+markers',line=dict(color=BLUE),marker=dict(size=10,color=BLUE),error_x=dict(array=t.upper-t.odds_ratio,arrayminus=t.odds_ratio-t.lower,symmetric=False),customdata=t[['n','lower','upper']],hovertemplate='%{y}<br>OR %{x:.3f}<br>95% interval %{customdata[1]:.3f}–%{customdata[2]:.3f}<br>n=%{customdata[0]}<extra></extra>'));p.add_vline(x=1,line_dash='dash',line_color=GRAY);p.update_xaxes(type='log',title='Male versus female odds ratio (log scale)');p.update_yaxes(autorange='reversed');return p
