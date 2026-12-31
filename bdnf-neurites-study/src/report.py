"""Compact, vector-based four-page report. Figures and values come from results/."""
from pathlib import Path
import json, csv
from .charts import records
from .study import ROOT

def report(out,path):
    from reportlab.pdfgen.canvas import Canvas
    from reportlab.lib.colors import HexColor
    from reportlab.pdfbase import pdfmetrics as fonts
    from reportlab.pdfbase.ttfonts import TTFont
    from reportlab.lib.utils import simpleSplit, ImageReader
    from reportlab import __file__ as rl
    for key,f in [('R','Vera.ttf'),('B','VeraBd.ttf'),('I','VeraIt.ttf')]:
        fonts.registerFont(TTFont(key,str(Path(rl).parent/'fonts'/f)))
    W,H=612,792
    c=Canvas(str(path),pagesize=(W,H),invariant=1)
    c.setTitle('BDNF density in human cortical neurons | A donor and batch reanalysis')
    c.setAuthor('Open-data reanalysis | AI-assisted research draft')
    navy='#112e41';teal='#006c64';grey='#476270';blue='#344c84';light='#e3f3f0';grid='#d6e2e3'
    rust='#994523';pale='#f3f6f7'
    def rect(x,y,w,h,col):
        c.setFillColor(HexColor(col));c.rect(x,H-y-h,w,h,stroke=0,fill=1)
    def line(x,y,u,v,col=grid,lw=.65):
        c.setStrokeColor(HexColor(col));c.setLineWidth(lw);c.line(x,H-y,u,H-v)
    def txt(x,y,s,size=10.5,font='R',col=navy,align='left'):
        c.setFillColor(HexColor(col));c.setFont(font,size)
        wid=fonts.stringWidth(s,font,size)
        left={'left':x,'right':x-wid,'center':x-wid/2}[align]
        if left<15 or left+wid>W-15: raise ValueError((s,left,wid))
        c.drawString(left,H-y,s)
    def para(x,y,s,w=528,sz=10.5,leading=15,cx=navy,font='R'):
        parts=simpleSplit(s,font,sz,w)
        for t in parts:txt(x,y,t,sz,font,cx);y+=leading
        return y
    def frame(page,section):
        rect(0,0,W,6,teal)
        txt(41,37,'NEUROSCIENCE    /    SECONDARY ANALYSIS',9,'B',teal)
        txt(571,37,section.upper(),8.5,'B',grey,'right')
        line(41,50,571,50)
        line(41,746,571,746)
        txt(41,765,'Schmidt et al.  /  eLife 104006  /  Reanalysis of public measurements',8.5,'R',grey)
        txt(571,765,str(page)+'   /   4',9,'B',teal,'right')
    def head(y,s):txt(41,y,s,14,'B')
    def table(y,head,lines,widths,hi=(),height=22,fs=9.5):
        require=sum(widths); assert require==530
        for n,r in enumerate([head,*lines]):
            if n==0:rect(41,y,530,height,navy)
            elif n in hi:rect(41,y,530,height,light)
            elif n%2:rect(41,y,530,height,pale)
            px=41
            for k,(s,w) in enumerate(zip(r,widths,strict=True)):
                ft='B' if n==0 or n in hi else 'R'
                if fonts.stringWidth(s,ft,fs)>w-12:raise ValueError((s,w))
                txt(px+8 if not k else px+w-8,y+height*.663,s,fs,ft,
                    '#ffffff' if not n else (teal if n in hi else navy),'left' if not k else 'right')
                px+=w
            y+=height
        line(41,y,571,y);return y
    def note(y,title,body,height=74):
        rect(41,y,530,height,light);rect(41,y,3.5,height,teal)
        txt(55,y+19,title,10,'B',teal)
        end=para(55,y+37,body,498,10.1,14)
        assert end-9<y+height, (title,end-y,height)
    def num(x):return f'{float(x):.3f}'
    def dif(x):return f'{float(x):+.3f}'
    s=json.loads((out/'summary.json').read_text())
    def r(name):return records(out/(name+'.csv'))
    w=s['primary_weights'];group=r('batches');donors=r('donors');lc=s['omit_line']
    a,b,h,l=[v[-1] for v in s['coverage_steps']]
    source=json.loads((ROOT/'data/references.json').read_text())
    frame(1,'01     Main finding')
    txt(41,89,'BDNF density after psilocin exposure',24,'B')
    para(41,115,'In human cortical neuron cultures, was the 24-hour difference consistent across donors, and what can the available batches tell us at 48 hours?',528,12.5,17,grey)
    rect(41,158,530,89,light)
    for x,num1,label,what in [(55,dif(a),'24 h vs control','4 lines, 11 batches'),(236,dif(h),'24 h vs control','3 lines, 4 batches'),(412,dif(l),'48 h vs control','Same 3 lines, 4 batches')]:
        txt(x,192,num1,23,'B',teal);txt(x,215,label,10.5,'B');txt(x,232,what,9.6,'R',grey)
    for x in (217,395):line(x,170,x,234,'#adcfc8')
    txt(41,265,'Units: BDNF-positive particles per micrometre of neurite. Batches are matched within donor lines.',9.2,'R',grey)
    head(299,'The difference was positive in every donor line')
    para(41,320,'The public table contains 1,142 neurite measurements, not 1,142 independent biological replicates. I compared conditions within each batch, then gave every donor line equal weight. Ten of eleven matched batches had a positive difference. Line 11, batch 5 was slightly negative (-0.007).'.replace('I compared','The analysis compared'))
    table(384,['Donor line','Matched batches','Control','24 h','Difference'],
       [[x['line'],x['matched_batches'],num(x['control']),num(x['h24']),dif(x['delta'])] for x in donors]+
       [['Equal donors','11',num(w[3][1]),num(w[3][2]),dif(a)]],[111,123,100,86,110],hi=(5,),height=22)
    head(553,'What looks like a decline also reflects who was measured')
    para(41,575,'Only four batches have all three groups. Those batches already had a smaller contrast at 24 hours. Comparing their 48-hour result with the full 24-hour result would mix a change in sample composition with a change in the means.')
    note(638,'What can we conclude?',f'On the same four batches, the difference at 48 hours was {dif(l-h)} particles/µm relative to 24 hours. The samples differ across conditions. These data cannot establish how long the response lasts within an individual neuron.',88)
    c.showPage()
    frame(2,'02     Reproduction and weighting')
    txt(41,89,'From segments to donors',24,'B')
    para(41,115,'The source team counted BDNF-positive spots in microscopy regions and divided by neurite length. One row represents a segment. Several regions can come from one image. The donor line is the highest identifiable biological grouping in these tables. [1, 2]',528,10.7,15,grey)
    head(182,'First, reproduce the published summaries')
    para(41,203,'The pooled means are 1.498 in 613 controls and 2.642 in 529 exposed segments. The sample SDs are 1.157 and 1.934. These round to the source values. This checks Figure 2C summaries, not the authors’ significance tests or the original image segmentation.')
    table(266,['How measurements are weighted','Control','24 h','Difference'],
         [[name,num(v[1]),num(v[2]),dif(v[3])] for name,v in zip(['All segments, including unmatched controls','Segments from matched batches only','Each matched batch equally','Each donor equally, using batch means','Each donor equally, using batch medians'],w)],
         [278,77,74,101],hi=(4,),height=23,fs=9.2)
    head(436,'Why the estimate changes')
    para(41,458,'Two groups lack an exposed arm: line 13, batch 4 and line 14, batch 2. Both have relatively low control means. Removing these 90 unmatched controls moves the pooled difference from +1.144 to +0.991. Balancing the batches within donors then changes it to +0.964.')
    para(41,532,'Line 11 contributed five matched batches. Line 14 contributed one. Equal weighting gives these donors the same influence. This answers a question about the observed lines rather than a typical measured segment. No individual control segment was paired to a treated segment.')
    head(602,'How much does a single line matter?')
    para(41,624,f'Leaving out one donor at a time gives differences from {dif(min(lc))} to {dif(max(lc))}. The direction holds, but the range is an influence check, not a confidence interval. Four lines give little information about the wider population.')
    note(675,'Uncertainty depends on assumptions','A t interval assuming independent, normally distributed line differences is +0.491 to +1.437. With four lines, those assumptions are hard to assess. See Methods for a sign sensitivity check.',63)
    c.showPage()
    frame(3,'03     Time and coverage')
    txt(41,89,'What changed between 24 and 48 hours?',22,'B')
    para(41,116,'Figure 2, supplement 1G includes 520 control, 478 early and 170 later rows. Only four donor-batch groups contain all three conditions. There is one control code, not a separate control for each time point. [2]',528,10.7,15,grey)
    c.drawImage(ImageReader(str(ROOT/'figures/contrasts.png')),33,H-432,width=546,height=273)
    head(464,'Compare the same groups at both times')
    vals=[x for x in r('time') if x['level']!='batch']
    table(480,['Line','Control','24 h','48 h','24 h - ctrl','48 h - ctrl','48 h - 24 h'],
         [[v['line'] if v['line']!='all' else 'Balanced',*[num(v[k]) for k in ('control','h24','h48')],
          *[dif(v[k]) for k in ('d24','d48','d48_minus_24')]] for v in vals],
          [88,72,61,61,80,80,88],hi=(4,),height=21,fs=9)
    para(41,614,'Keeping the three donors available at 48 hours changes the 24-hour estimate by only -0.014. Restricting those donors to the four complete batches changes it by another -0.573. Only then does changing the time point reduce the contrast by 0.101. This breakdown depends on the order of restrictions.')
    note(678,'Why the supplement is not a replication','All 998 control and 24-hour rows have a match in Figure 2C by line, batch, code and density. Without unique image IDs, the overlap is a reason to keep the panels separate.',59)
    c.showPage()
    frame(4,'04     Measurement checks and limits')
    txt(41,89,'Can the measurements be rebuilt?',23,'B')
    para(41,115,'The compartment workbook supplies both the counts and the segment lengths. Its 180 rows yield 360 density calculations. All agree with the supplied values to within 0.0000000001 particles/µm. This checks the arithmetic, not which spots were detected.',528,10.5,15,grey)
    head(180,'A useful distinction: which unit gets equal weight?')
    vals=[q for q in s['s2f'] if q[1]=='both']
    table(196,['Compartment label','Control','24 h','Per segment','Per length'],
     [[v[0],num(v[2]),num(v[3]),dif(v[4]),dif(v[7])] for v in vals],[150,82,74,109,115],height=22)
    para(41,279,'The first two columns of numbers are means of segment densities. The last two are treated minus control, using either equal segments or total count divided by total length in each condition. Both differences are positive in each of two batches from line 14. This does not establish a difference between compartments.')
    head(358,'Two other imaging endpoints')
    para(41,379,'Branching. The observed counts at 25 and 50 µm recover six published group summaries. Three rows have no radial measurements but their formulas give totals of zero. Excluding those rows raises the control average from 10.90 to 11.13 total intersections. Unobserved radii cannot automatically be called zeros.')
    para(41,456,'Synaptic markers. The analysis verified 2,700 ratios in the marker table. The mean PSD-95 particle density was higher in all four compared batches at day 4, but only two at day 10. This is a separate exposure schedule in two lines. Marker counts do not demonstrate synaptic function.')
    head(531,'What would help next?')
    para(41,552,'Ask for the original multichannel image stacks, calibration, ROI definitions, sample-to-image map and batch-specific detection settings. A blinded image audit could then test how much the density changes when particle thresholds or length measurements change.')
    line(41,611,571,611)
    txt(41,631,'Sources and scope',11,'B')
    for j,(title,url) in enumerate(source.items()):
        ty=650+17*j
        txt(41,ty,title,8.5,'R',grey)
        txt(571,ty,url.split('doi.org/')[-1],8.4,'B',teal,'right')
        c.linkURL(url,(41,H-ty-3,571,H-ty+10),relative=0,thickness=0)
    para(41,713,'Exploratory secondary analysis of public data, prepared with AI assistance. No new cell culture, raw-image measurements, patient outcomes or independent replication.',528,9,12,grey)
    c.showPage();c.save()
