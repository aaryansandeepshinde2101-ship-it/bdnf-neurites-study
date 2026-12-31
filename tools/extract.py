"""Optional round trip from unzipped public workbooks. Read-only, no Excel required.
Only for the single-sheet, A1-origin source tables identified in the manifest.
"""
import sys, hashlib, json, re, zipfile
import xml.etree.ElementTree as ET
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
NS='{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
def extract(path):
    with zipfile.ZipFile(path) as z:
        if sum(bool(re.fullmatch(r'xl/worksheets/sheet\d+.xml',p)) for p in z.namelist())!=1:
            raise ValueError('Expected one worksheet')
        strings=[''.join(x.itertext()) for x in ET.fromstring(z.read('xl/sharedStrings.xml'))]
        sheet=ET.fromstring(z.read('xl/worksheets/sheet1.xml')).find(NS+'sheetData')
        grid=[]
        for i,r in enumerate(sheet,1):
            if int(r.attrib['r'])!=i: raise ValueError('Row gap')
            data=[None]*(len(grid[0]) if grid else 0)
            for c in r:
                col=re.fullmatch(r'([A-Z])(\d+)',c.attrib['r'])
                if not col or int(col[2])!=i: raise ValueError('Unexpected cell coordinate')
                j=ord(col[1])-65
                if not i-1: data += [None]*(j+1-len(data))
                value=c.findtext(NS+'v')
                if value in ('',None):
                    if c.find(NS+'f') is not None: raise ValueError('Missing formula cache')
                    continue
                if c.get('t')=='s': value=strings[int(value)]
                elif c.get('t') in ('n',None):
                    value=float(value)
                    if value.is_integer(): value=int(value)
                else: raise ValueError('Bad cell type')
                data[j]=value
            grid.append(data)
    return grid
def digest(f): return hashlib.sha256(f.read_bytes()).hexdigest()
def compare(folder):
    files={p.name:p for p in folder.rglob('*.xlsx') if not p.name.startswith('._')}
    manifest=json.loads((ROOT/'data/manifest.json').read_text())
    for p,item in manifest.items():
        f=files[item['file']]
        expected=json.loads((ROOT/'data'/(p+'.json')).read_text())
        if extract(f)!=expected: raise ValueError('Data mismatch: '+p)
        print(p, 'all cells match;', 'file identical' if digest(f)==item['xlsx_sha256'] else 'original bytes differ')
if __name__=='__main__': compare(Path(sys.argv[1]))
