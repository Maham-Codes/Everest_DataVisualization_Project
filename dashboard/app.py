from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st
from inspect import signature
import plotly.graph_objects as go
from glacier_charts import BLUE, INK, GRAY, geography, map_chart, trajectory, year_grid, heatmap, waterfall, odds
ROOT=Path(__file__).parent/'evidence'
st.set_page_config(page_title='Everest | Glacier Edition',layout='wide',initial_sidebar_state='collapsed')
st.markdown("""<style>
[data-testid="stHeader"] {background:transparent; height:0!important; min-height:0!important;}
[data-testid="stToolbar"] {display:none!important;}
.block-container {padding: .5rem 1.5rem .75rem; max-width:1500px;}
[data-testid="stVerticalBlock"] {gap:.45rem;}
[data-testid="stHeading"], [data-testid="stHeadingWithActionElements"] {height:auto!important; min-height:2rem!important; overflow:visible!important;}
[data-testid="stHeading"] h1, [data-testid="stHeading"] h2, [data-testid="stHeading"] h3 {font-size:1.1rem!important; line-height:1.45!important; padding:0 0 .25rem!important; margin:0!important; height:auto!important; overflow:visible!important; white-space:normal!important;}
[data-testid="stMetric"] {background:#F1F7FA;border-radius:10px;padding:5px 12px;}
[data-testid="stPlotlyChart"] {min-width:0; margin-top:0!important;}
:focus-visible {outline:3px solid #163D56!important;outline-offset:3px!important;}
[data-testid="stRadio"] label {line-height:1.35;}
@media(max-width:760px){.block-container{padding-left:1rem;padding-right:1rem} [data-testid="stHorizontalBlock"]{flex-wrap:wrap} [data-testid="stHorizontalBlock"] > div{min-width:min(100%,300px);flex:1 1 300px!important}}
</style>""",unsafe_allow_html=True)

def chart_heading(text):
    st.markdown(f'<h3 style="font-size:1.1rem;line-height:1.45;margin:0;padding:0 0 4px;min-height:30px;box-sizing:border-box;color:#163D56;overflow:visible">{text}</h3>', unsafe_allow_html=True)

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
def show(fig, height=320):
    """Apply readable chart styling without changing the underlying analysis."""
    horizontal = any(t.type == 'bar' and t.orientation == 'h' for t in fig.data)
    legend_needed = fig.layout.showlegend is not False and sum(t.showlegend is not False for t in fig.data) > 1
    fig.update_layout(
        template='plotly_white', height=height, autosize=True,
        font=dict(size=13, color=INK),
        margin=dict(l=90 if horizontal else 48, r=14, t=12, b=62 if legend_needed else 48, pad=2),
        paper_bgcolor='white', plot_bgcolor='white',
        legend=dict(orientation='h', yanchor='top', y=-.18,
                    font=dict(size=13, color=INK)),
        hoverlabel=dict(bgcolor='white', font=dict(color=INK, size=14)),
    )
    for axis in (fig.update_xaxes, fig.update_yaxes):
        axis(automargin=True, tickfont=dict(size=12, color=INK),
             title_font=dict(size=12, color=INK),
             gridcolor='#CBD5E1', zerolinecolor='#64748B')
    if horizontal:
        fig.update_yaxes(dtick=1, showgrid=False, tickfont=dict(size=12, color=INK))
        fig.update_xaxes(rangemode='tozero', nticks=4, tickformat=',d')
        fig.update_layout(bargap=.18)
    fig.update_traces(selector=dict(type='heatmap'),
                      colorscale=[[0, '#DCEEF8'], [1, '#005A8D']],
                      colorbar=dict(tickfont=dict(color=INK, size=13),
                                    title=dict(font=dict(color=INK, size=14))))
    fig.update_traces(selector=dict(type='scatter', mode='lines+markers+text'),
                      line_width=3, textfont=dict(color=INK, size=13))
    fig.update_traces(selector=dict(type='waterfall'),
                      decreasing=dict(marker=dict(color='#475569')),
                      textfont=dict(color=INK, size=13))
    fig.update_traces(selector=dict(type='scattergeo'),
                      marker=dict(opacity=.9, line=dict(color=INK, width=1.5)))
    fig.update_annotations(font_color=INK)
    sizing = {"height": height} if "height" in signature(st.plotly_chart).parameters else {}
    st.plotly_chart(fig, use_container_width=True, **sizing, theme=None, config={'displaylogo': False, 'responsive': True})


def table_alternative(title, data, description):
    """Provide numerical access without relying on color or mouse hover."""
    with st.expander(f'{title}: data table and text alternative'):
        st.write(description)
        st.dataframe(data, hide_index=True, height=260)
        st.download_button(f'Download {title} data', data.to_csv(index=False),
                           f'{title.lower().replace(" ", "_")}.csv', 'text/csv',
                           key=f'data_{title}')


def details(d, method):
    with st.expander('Method, limitations and supporting data'):
        st.write(method)
        st.dataframe(d, hide_index=True, height=220)
        st.download_button('Download CSV', d.to_csv(index=False), 'evidence.csv', 'text/csv')

st.markdown('''<div style="background:#F1F7FA;border-radius:12px;padding:10px 20px;min-height:76px;position:relative;overflow:hidden"><svg aria-hidden="true" viewBox="-8 -18 516 128" preserveAspectRatio="xMaxYMax meet" style="position:absolute;right:0;bottom:0;height:100%;width:40%;pointer-events:none"><path d="M0 110 L110 40 L155 65 L260 5 L350 75 L400 38 L500 110Z" fill="#DCEEF8"/><path d="M110 40 L155 65 L260 5 L350 75 L280 43 L260 55 L235 32 L155 84Z" fill="#FFFFFF"/><path d="M0 110 L110 40 L155 65 L260 5 L350 75 L400 38 L500 110" fill="none" stroke="#80B9D8" stroke-width="2"/></svg><div style="position:relative"><small style="color:#005A8D;letter-spacing:2px">HIMALAYAN DATABASE · 1921–2019</small><h1 style="font-size:clamp(22px,2.4vw,30px);margin:0;line-height:1.3">EVEREST <span style="font-weight:400;color:#005A8D">| Beyond the Summit</span></h1></div></div>''',unsafe_allow_html=True)
page=st.radio('Story chapter',['Overview','History','Success','Hidden patterns','Risk','Explorer','Evidence'],horizontal=True,label_visibility='collapsed')
if page=='Overview':
    a,b,c=st.columns(3);a.metric('Member records','21,813');b.metric('Expeditions','2,145');c.metric('Recorded success','46.0%')
    d=geography(load('countries.csv'));a,b=st.columns([2,1]);
    with a: chart_heading('A global mountain');show(map_chart(d),280)
    with b: chart_heading('Top citizenship groups');show(px.bar(d.sort_values('member_records'),x='member_records',y='citizenship',orientation='h',color_discrete_sequence=[BLUE],labels={'member_records':'Records','citizenship':''}),280)
    table_alternative('Citizenship counts', d[['citizenship','member_records']].sort_values('member_records',ascending=False), 'Nepal has the largest recorded citizenship group. The map and bars show the same counts.')
    st.caption('Top ten recorded citizenship labels; points are representative locations, not origins or routes.');details(d,'Ranked counts, not country success rates. Citizenship is not residence; historical labels are not reassigned.')
elif page=='History':
    d=load('decade_metrics.csv');a,b=st.columns(2)
    with a: chart_heading('Success and risk trajectory');show(trajectory(d).update_traces(cliponaxis=False))
    grid = year_grid(load('annual.csv'))
    with b:
        chart_heading('A century in one view')
        show(heatmap(grid), 350)
    table_alternative('Success and risk trajectory', d.query('decade >= 1980'), 'Recorded summit success and death proportions by decade.')
    table_alternative('Annual success heatmap', grid[['year','member_records','shown','status']].rename(columns={'shown':'reported_success_pct'}), 'Darker cells indicate higher recorded success. Crosses mean no records; hollow circles indicate fewer than 30 records. Suppressed rates remain blank.')
    st.caption('1980s to 2010s: success rose from 8.71% to 62.47%; recorded death proportion fell from 2.90% to 0.94%.');details(d,'Normalize counts by recorded members. Historical coverage varies. Year grid distinguishes missing records and small groups.')
elif page=='Success':
    d=load('subset_flow.csv');q=load('within_expedition_oxygen.csv');a,b=st.columns(2)
    with a: chart_heading('Building a comparable population');show(waterfall(d).update_xaxes(tickangle=-20),320)
    with b:
        chart_heading('Within expedition oxygen association');f=go.Figure(go.Scatter(x=q.rd_pp,y=q.group,mode='markers',marker=dict(color=BLUE,size=12),error_x=dict(array=q.upper-q.rd_pp,arrayminus=q.rd_pp-q.lower,symmetric=False)));f.update_xaxes(title='Success difference (percentage points)',range=[0,100]);show(f)
    table_alternative('Population selection', d, 'Counts retained at each successive eligibility step.')
    st.caption('71.58 percentage point weighted difference; retrospective association, not a causal effect.');details(q,'Overlap weights and expedition bootstrap intervals; excluding 2014–2015 is a sensitivity check.')
elif page=='Hidden patterns':
    d=load('sex_stages.csv');a,b=st.columns([2,1]);
    with a: chart_heading('When the apparent association reverses');show(odds(d),320)
    with b: st.metric('Crude odds ratio','1.32');st.metric('Restricted odds ratio','0.83');st.metric('Adjusted odds ratio','1.06');st.caption('Adjusted interval includes one; avoid demographic screening from crude rates.')
    details(d,'Population restriction and logistic adjustment change the estimand. Clustered 95% intervals; no claim of equality.')
elif page=='Risk':
    d=load('decade_metrics.csv').query('decade>=1980');q=load('annual_anomalies.csv');a,b=st.columns(2)
    with a: chart_heading('Counts versus proportions');f=px.bar(d,x='decade',y='deaths',color_discrete_sequence=[BLUE],hover_data=['deaths_pct','n'],labels={'decade':'Decade','deaths':'Recorded deaths','deaths_pct':'Recorded death proportion (%)','n':'Member records'});show(f)
    with b:
        chart_heading('Historical anomalies');f=px.line(q,x='year',y='rate',markers=True,color_discrete_sequence=[BLUE],labels={'year':'Year','rate':'Recorded summit success (%)'});r=q[q.flag.astype(str).str.lower().isin(['true','1'])];f.add_scatter(x=r.year,y=r.rate,mode='markers',name='Flagged',marker=dict(symbol='diamond-open',size=12,color=BLUE));f.update_yaxes(range=[0,100]);show(f)
    table_alternative('Historical anomalies', q[['year','n','rate','fitted','flag']], 'Observed annual success, fitted values and anomaly flags. Flags do not identify causes.')
    table_alternative('Recorded deaths by decade', d, 'Counts and recorded death proportions by decade.')
    st.caption('Breakpoint unstable; sparse subgroup fatality contrasts withheld.');details(d,'Counts and rates answer different questions; anomaly flags do not establish historical causes.')
elif page=='Explorer':
    d=load('explorer.csv');a,b,c,e=st.columns(4);years=a.slider('Years',int(d.year.min()),int(d.year.max()),(int(d.year.min()),int(d.year.max())));d=d[d.year.between(*years)]
    for col,widget in zip(['season','role_group','member_type'],[b,c,e]):
        options=sorted(d[col].dropna().unique());chosen=widget.selectbox(col.replace('_',' ').title(),['All']+options);d=d if chosen=='All' else d[d[col]==chosen]
    n=int(d.records.sum());st.caption(f'{n:,} selected records · Descriptive filters only; fixed statistical estimates are unchanged.')
    if n<30:st.warning('Rates withheld for fewer than 30 records.')
    else:
        g=d.groupby('year',as_index=False)[['records','summits']].sum();g['success_pct']=(100*g.summits/g.records).where(g.records>=30);g=g.set_index('year').reindex(range(years[0],years[1]+1)).rename_axis('year').reset_index();g.loc[g.records.lt(30),'summits']=float('nan');show(px.line(g,x='year',y='success_pct',markers=True,color_discrete_sequence=[BLUE],labels={'year':'Year','success_pct':'Recorded summit success (%)'}).update_yaxes(range=[0,100]),310);details(g,'Missing years remain gaps; rates below 30 records withheld.')
else:
    d=load('final_evidence_ledger.csv');chart_heading('Evidence and decisions');st.dataframe(d,hide_index=True,height=340);st.caption('Observational evidence, not causal or individual safety predictions. Glacier Blue is from the Okabe–Ito palette.');st.download_button('Download evidence ledger',d.to_csv(index=False),'evidence.csv','text/csv')

with st.expander('Accessibility and reading guide'):
    st.write('Charts use dark text, a sequential blue scale, labelled axes, and distinct symbols where appropriate. Supporting tables provide numerical alternatives to chart hover. Use Tab to reach controls and browser zoom to enlarge text. The History page has been visually checked with four Chrome color vision simulations; reduced contrast revealed readability limitations. Full keyboard and screen reader testing of this revision remains pending.')
