"""Build a standalone HTML file. The browser recomputes estimates from group summaries."""
from pathlib import Path
import json
from .study import ROOT, cells, mean, median
def build(D,output):
    records={}
    for key in ('2C','S2G'):
        records[key]=[{'line':i,'batch':b,'groups':{a:[len(x),mean(x),median(x)] for a,x in g.items()}}
                      for (i,b),g in sorted(cells(D[key]).items())]
    template=(ROOT/'src/template.html').read_text()
    output.write_text(template.replace('@@DATA@@',json.dumps(records,separators=(',',':'))),encoding='utf-8')
