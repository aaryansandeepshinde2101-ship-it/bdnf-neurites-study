"""Analysis and figure generation for the published BDNF measurements."""
from src.study import ROOT,run,load
from src.explorer import build
import sys

def main():
    summary=run()
    build(load(),ROOT/'explore.html')
    print('Figure 2C | balanced 24 h minus control: %+.6f particles/um' % summary['mean_difference'])
    print('Common support | 24 h, 48 h and 48 h minus 24 h:',*(format(x,'+.6f') for x in summary['time_deltas']))
    print('Recalculated:',summary['compartment_ratios'],'compartment densities.')
    print('Wrote results/ and explore.html')
    if '--publish' in sys.argv:
        from src.charts import plots
        from src.report import report
        plots(ROOT/'results',ROOT/'figures')
        report(ROOT/'results', ROOT/'BDNF-study.pdf')
        print('Rebuilt figures and report.')
if __name__=='__main__': main()
