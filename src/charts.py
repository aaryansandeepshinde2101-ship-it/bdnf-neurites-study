"""Presentation layer. No statistics are recomputed at the neurite level here."""
from pathlib import Path
import csv
def records(file):
    with file.open(encoding='utf8') as f: return list(csv.DictReader(f))
def plots(out,dest):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'axes.edgecolor':'#a9bdc8',
       'text.color':'#142f3c','axes.labelcolor':'#365365','xtick.color':'#456374',
       'ytick.color':'#254352','axes.spines.top':False,'axes.spines.right':False,
       'axes.spines.left':False,'axes.spines.bottom':False,'axes.axisbelow':True,
       'xtick.major.size':0,'ytick.major.size':0})
    dest.mkdir(exist_ok=True)
    teal='#00766b'; blue='#334e91'; light='#c5d6da'; dark='#152c3e'; neg='#ad462a'
    batches=records(out/'batches.csv'); lines=records(out/'donors.csv')
    contrasts=records(out/'coverage_steps.csv')
    fig=plt.figure(figsize=(12.2,6.1),facecolor='white')
    fig.text(.031,.915,'Which groups support the BDNF comparison?',size=22,weight='bold',color=dark)
    fig.text(.032,.849,'Treated minus control, in BDNF-positive particles per µm of neurite. The units are the same in both panels.',size=12,color='#395565')
    a=fig.add_axes([.125,.206,.328,.538]);b=fig.add_axes([.623,.206,.306,.538])
    fig.text(.032,.757,'A    Batches within each donor at 24 h',size=13.2,weight='bold')
    fig.text(.535,.757,'B    Later measurements cover fewer batches',size=13.2,weight='bold')
    for ax in (a,b):
        ax.axvline(0,color='#708994',lw=1,zorder=0);ax.grid(axis='x',color='#e2e9ec',lw=.9)
    for j,row in enumerate(lines):
        values=[float(v['delta']) for v in batches if v['line']==row['line'] and v['delta']]
        y=3-j; d=float(row['delta'])
        a.hlines(y,min(values),max(values),color=light,lw=2.3,zorder=2)
        for n,z in enumerate(values):
            yy=y if len(values)==1 else y+.16+(n-(len(values)-1)/2)*.084
            a.scatter(z,yy,s=58,ec='white',lw=.8,color=teal if z>0 else neg,zorder=3)
        a.scatter(d,y-(.075 if len(values)>1 else 0),marker='D',s=86,color=dark,ec='white',lw=1.15,zorder=4)
        a.text(2.98,y,f'{d:+.3f}',ha='right',va='center',size=10.6,weight='bold')
    a.set(xlim=(-.18,3.04),ylim=(-.45,3.48),xticks=[0,.5,1,1.5,2,2.5])
    a.set_yticks([3,2,1,0],['Line '+v['line'] for v in lines]);a.tick_params(axis='y',pad=9)
    labs=['24 h   ·   all 11','24 h   ·   10','24 h   ·   4','48 h   ·   4']
    for j,row in enumerate(contrasts):
        y=3-j;v=float(row['delta']);col=[blue,blue,teal,teal][j]
        b.hlines(y,0,v,color=col,lw=2.6)
        b.scatter(v,y,s=110,color=col,ec='white',lw=1.25,zorder=3)
        b.text(v+.049,y,f'{v:+.3f}',va='center',size=11.4,weight='bold',color=col)
    b.set(xlim=(-.02,1.25),ylim=(-.45,3.48),xticks=[0,.25,.5,.75,1])
    b.set_yticks([3,2,1,0],labs);b.tick_params(axis='y',pad=7,labelsize=10.7)
    fig.text(.032,.088,'Circles: batches. Diamonds: donor averages.',fontsize=10.4)
    fig.text(.032,.045,'Line 14 has just one batch, so the symbols overlap.',fontsize=10.4,color='#4c6270')
    fig.text(.535,.088,'Last two rows: the same four batches and three donors.',fontsize=10.4)
    fig.text(.535,.045,'Every donor has equal weight within each estimate.',fontsize=10.4,color='#4c6270')
    fig.savefig(dest/'contrasts.png',dpi=175,facecolor='white',metadata={'Software':'bdnf-neurites'})
    plt.close(fig)
