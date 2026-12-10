from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st
from glacier_charts import *
ROOT=Path(__file__).parent/'evidence'
st.set_page_config(page_title='Everest | Glacier Edition',layout='wide',initial_sidebar_state='collapsed')
st.markdown('''<style>.block-container{padding-top:3.1rem;padding-bottom:1rem;max-width:1500px} h1,h2,h3{padding-top:.15rem!important;padding-bottom:.25rem!important;line-height:1.25!important;overflow:visible!important;overflow-wrap:anywhere} [data-testid="stMetric"]{background:#F1F7FA;border-radius:10px;padding:8px 14px} div[data-testid="stVerticalBlock"]{gap:.45rem}</style>''',unsafe_allow_html=True)
@st.cache_data
def load(name):
    direct = ROOT / name

    if direct.is_file():
        return pd.read_csv(direct)

    paths = sorted(ROOT.rglob(name))

    if not paths:
        raise FileNotFoundError(f"Missing evidence file: {name}")

    if len(paths) > 1:
        raise ValueError(
            f"Multiple copies of {name} found: {paths}"
        )

    return pd.read_csv(paths[0])
def show(fig,height=315):
    fig.update_layout(template='plotly_white',height=height,font=dict(size=12,color=INK),margin=dict(l=20,r=24,t=28,b=60),paper_bgcolor='white',plot_bgcolor='white',legend=dict(orientation='h',yanchor='top',y=-.20));fig.update_xaxes(automargin=True);fig.update_yaxes(automargin=True);st.plotly_chart(fig,use_container_width=True,config={'displaylogo':False})
def details(d,method):
    with st.expander('Method, limitations and supporting data'):
        st.write(method);st.dataframe(d,hide_index=True,height=220);st.download_button('Download CSV',d.to_csv(index=False),'evidence.csv','text/csv')
st.markdown('''<div style="background:#F1F7FA;border-radius:12px;padding:12px 22px;min-height:96px;position:relative;overflow:hidden"><svg aria-hidden="true" viewBox="-8 -18 516 128" preserveAspectRatio="xMaxYMax meet" style="position:absolute;right:0;bottom:0;height:100%;width:40%;pointer-events:none"><path d="M0 110 L110 40 L155 65 L260 5 L350 75 L400 38 L500 110Z" fill="#DCEEF8"/><path d="M110 40 L155 65 L260 5 L350 75 L280 43 L260 55 L235 32 L155 84Z" fill="#FFFFFF"/><path d="M0 110 L110 40 L155 65 L260 5 L350 75 L400 38 L500 110" fill="none" stroke="#80B9D8" stroke-width="2"/></svg><div style="position:relative"><small style="color:#0072B2;letter-spacing:2px">HIMALAYAN DATABASE · 1921–2019</small><h1 style="font-size:clamp(22px,2.4vw,30px);margin:0;line-height:1.3">EVEREST <span style="font-weight:400;color:#0072B2">| Beyond the Summit</span></h1></div></div>''',unsafe_allow_html=True)
page=st.radio('Story chapter',['Overview','History','Success','Hidden patterns','Risk','Explorer','Evidence'],horizontal=True,label_visibility='collapsed')
if page=='Overview':
    a,b,c=st.columns(3);a.metric('Member records','21,813');b.metric('Expeditions','2,145');c.metric('Recorded success','46.0%')
    d=geography(load('countries.csv'));a,b=st.columns([2,1]);
    with a: st.subheader('A global mountain');show(map_chart(d),290)
    with b: st.subheader('Top citizenship groups');show(px.bar(d.sort_values('member_records'),x='member_records',y='citizenship',orientation='h',color_discrete_sequence=[BLUE],labels={'member_records':'Records','citizenship':''}),290)
    st.caption('Top ten recorded citizenship labels; points are representative locations, not origins or routes.');details(d,'Ranked counts, not country success rates. Citizenship is not residence; historical labels are not reassigned.')
elif page=='History':
    d=load('decade_metrics.csv');a,b=st.columns(2)
    with a: st.subheader('Success and risk trajectory');show(trajectory(d).update_traces(cliponaxis=False))
    with b: st.subheader('A century in one view');show(heatmap(year_grid(load('annual.csv'))))
    st.caption('1980s to 2010s: success rose from 8.71% to 62.47%; recorded death proportion fell from 2.90% to 0.94%.');details(d,'Normalize counts by recorded members. Historical coverage varies. Year grid distinguishes missing records and small groups.')
elif page=='Success':
    d=load('subset_flow.csv');q=load('within_expedition_oxygen.csv');a,b=st.columns(2)
    with a: st.subheader('Building a comparable population');show(waterfall(d).update_xaxes(tickangle=-25),340)
    with b:
        st.subheader('Within expedition oxygen association');f=go.Figure(go.Scatter(x=q.rd_pp,y=q.group,mode='markers',marker=dict(color=BLUE,size=12),error_x=dict(array=q.upper-q.rd_pp,arrayminus=q.rd_pp-q.lower,symmetric=False)));f.update_xaxes(title='Success difference (percentage points)',range=[0,100]);show(f)
    st.caption('71.58 percentage point weighted difference; retrospective association, not a causal effect.');details(q,'Overlap weights and expedition bootstrap intervals; excluding 2014–2015 is a sensitivity check.')
elif page=='Hidden patterns':
    d=load('sex_stages.csv');a,b=st.columns([2,1]);
    with a: st.subheader('When the apparent association reverses');show(odds(d),320)
    with b: st.metric('Crude odds ratio','1.32');st.metric('Restricted odds ratio','0.83');st.metric('Adjusted odds ratio','1.06');st.caption('Adjusted interval includes one; avoid demographic screening from crude rates.')
    details(d,'Population restriction and logistic adjustment change the estimand. Clustered 95% intervals; no claim of equality.')
elif page=='Risk':
    d=load('decade_metrics.csv').query('decade>=1980');q=load('annual_anomalies.csv');a,b=st.columns(2)
    with a: st.subheader('Counts versus proportions');f=px.bar(d,x='decade',y='deaths',color_discrete_sequence=[BLUE],hover_data=['deaths_pct','n']);show(f)
    with b:
        st.subheader('Historical anomalies');f=px.line(q,x='year',y='rate',markers=True,color_discrete_sequence=[BLUE]);r=q[q.flag.astype(str).str.lower().isin(['true','1'])];f.add_scatter(x=r.year,y=r.rate,mode='markers',name='Flagged',marker=dict(symbol='diamond-open',size=12,color=BLUE));f.update_yaxes(range=[0,100]);show(f)
    st.caption('Breakpoint unstable; sparse subgroup fatality contrasts withheld.');details(d,'Counts and rates answer different questions; anomaly flags do not establish historical causes.')
elif page=='Explorer':
    d=load('explorer.csv');a,b,c,e=st.columns(4);years=a.slider('Years',int(d.year.min()),int(d.year.max()),(int(d.year.min()),int(d.year.max())));d=d[d.year.between(*years)]
    for col,widget in zip(['season','role_group','member_type'],[b,c,e]):
        options=sorted(d[col].dropna().unique());chosen=widget.selectbox(col.replace('_',' ').title(),['All']+options);d=d if chosen=='All' else d[d[col]==chosen]
    n=int(d.records.sum());st.caption(f'{n:,} selected records · Descriptive filters only; fixed statistical estimates are unchanged.')
    if n<30:st.warning('Rates withheld for fewer than 30 records.')
    else:
        g=d.groupby('year',as_index=False)[['records','summits']].sum();g['success_pct']=(100*g.summits/g.records).where(g.records>=30);g=g.set_index('year').reindex(range(years[0],years[1]+1)).rename_axis('year').reset_index();show(px.line(g,x='year',y='success_pct',markers=True,color_discrete_sequence=[BLUE]).update_yaxes(range=[0,100]),310);details(g,'Missing years remain gaps; rates below 30 records withheld.')
else:
    d=load('final_evidence_ledger.csv');st.subheader('Evidence and decisions');st.dataframe(d,hide_index=True,height=340);st.caption('Observational evidence, not causal or individual safety predictions. Glacier Blue is from the Okabe–Ito palette.');st.download_button('Download evidence ledger',d.to_csv(index=False),'evidence.csv','text/csv')
