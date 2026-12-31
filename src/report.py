"""Two-page research brief; estimates come from machine-readable output tables."""
from reportlab.lib.colors import HexColor
from reportlab.pdfgen import canvas
from reportlab.lib.utils import simpleSplit, ImageReader
from .charts import rows, INK, TEAL, QUIET, HAIR, MIST, AMBER, OLIVE

W, H = 612, 840


def report(results, target):
    figures = results.parent / "figures"
    steps = rows(results, "coverage_steps")
    all24, lines24, early, late = (float(r['delta']) for r in steps)
    batches = [float(row["delta"]) for row in rows(results,'batches') if row["delta"]]
    single = next(r["line"] for r in rows(results,"donors") if int(r["matched_batches"]) == 1)
    positive = sum(b>0 for b in batches)
    c = canvas.Canvas(str(target), pagesize=(W,H), invariant=1)
    c.setTitle('BDNF particle density after psilocin exposure')
    c.setSubject('Secondary analysis of human cortical neuron culture data')
    c.setCreator("BDNF secondary analysis")
    c.setAuthor('BDNF study | AI-assisted secondary analysis')

    def txt(x, y, value, size=11, color=INK, bold=False, right=False):
        c.setFont("Helvetica-Bold" if bold else "Helvetica",size)
        c.setFillColor(HexColor(color))
        (c.drawRightString if right else c.drawString)(x,H-y,value)

    def body(x, y, value, width=528, size=11, lead=15.2, color=INK):
        for line in simpleSplit(value, "Helvetica", size, width):
            txt(x,y,line,size,color)
            y+=lead
        return y

    def rect(x,y,w,h,col):
        c.setFillColor(HexColor(col));c.rect(x,H-y-h,w,h,stroke=0,fill=1)

    def asset(name,x,y,w,h):
        c.drawImage(ImageReader(str(figures/name)),x,H-y-h,w,h,preserveAspectRatio=True,anchor='c')

    def header(page, title, sub):
        rect(0,0,612,5,TEAL)
        txt(42,36,'CELLULAR NEUROSCIENCE     /     SECONDARY ANALYSIS',9,TEAL,True)
        txt(570,36,f'{page}   /   2',10,QUIET,True,True)
        rect(42,50,528,1,HAIR)
        txt(42,83,title,23,INK,True)
        txt(42,106,sub,12,QUIET)

    def footer():
        rect(42,772,528,.8,HAIR)
        txt(42,790,'Schmidt et al.  |  eLife, Figure 2',9,TEAL,True)
        txt(230,790,'Dryad measurement tables',9,TEAL,True)
        c.linkURL('https://doi.org/10.7554/eLife.104006',(42,H-795,223,H-777),relative=0)
        c.linkURL('https://doi.org/10.5061/dryad.xsj3tx9w3',(230,H-795,391,H-777),relative=0)
        txt(42,809,'The authors collected the data. AI assisted with code, figures and writing for this reanalysis.',9,QUIET)
        c.showPage()

    header(1,'BDNF density after psilocin exposure','Human iPSC-derived cortical neurons in culture   /   Four donor lines')
    rect(42,126,528,79,INK)
    txt(57,161,f'{all24:+.3f}',25,OLIVE,True)
    txt(58,183,'particles per µm',11,'#E4F1E9')
    txt(208,155,'All four lines had a higher mean density at 24 h.',13,'#FFFFFF',True)
    body(208,176,'The estimate gives each line equal weight, even though they contributed different numbers of culture batches.',339,10.5,13,'#E1F0EE')
    asset('microscopy.png',42,222,269,177)
    txt(330,245,'What the researchers counted',14,INK,True)
    body(330,268,'BDNF stands for brain-derived neurotrophic factor. The researchers counted fluorescent particles positive for BDNF along neurites and divided by neurite length.',238,11,15)
    body(330,343,'The images show the assay. The estimates below come from published measurements, not new counts from these images.',238,10.4,14,QUIET)
    txt(42,417,'Schmidt et al., eLife, Fig. 2A, cropped to one panel (CC BY). Ctrl: control. Psi: 24 h after exposure. Bar: 50 µm.',9,QUIET)
    c.linkURL('https://doi.org/10.7554/eLife.104006',(42,H-421,208,H-404),relative=0)
    c.linkURL('https://creativecommons.org/licenses/by/4.0/',(254,H-421,299,H-404),relative=0)
    rect(42,435,528,1,HAIR)
    asset('donor-lines.png',34,446,544,240.27)
    body(42,710,f'{positive} of {len(batches)} batches had positive differences. The smallest was {min(batches):+.3f} particles/µm. Line {single} had only one matched batch, so the batch and line estimates coincide.',528,11,15)
    footer()

    header(2,'What changes at 48 hours?','Four batches from three donor lines had both time points and a control group.')
    body(42,144,'The full 24-hour comparison includes batches with no 48-hour measurement. Restricting the earlier estimate to the same batches separates the change in the sample from the difference between time points.',528,11.5,16)
    asset('batch-coverage.png',32,194,548,215.55)
    rect(42,424,528,89,INK)
    for x,n,title,sub in [(57,early-all24,'Different samples','24 h, restricted minus full'),(326,late-early,'Same four batches','48 h minus 24 h')]:
        txt(x,446,title,11,'#FFFFFF',True)
        txt(x,475,f'{n:+.3f}',22,OLIVE,True)
        txt(x+89,474,'particles/µm',11,'#E2F1ED')
        txt(x,499,sub,10.5,'#E2F1ED')
    rect(302,441,.8,56,'#637C79')
    txt(42,548,'The four batches already differed at 24 hours',16,INK,True)
    end = body(42,571,f'The 24-hour difference fell from {all24:+.3f} to {early:+.3f} particles/µm when the analysis included only the batches also measured at 48 hours. For these same batches, the 48-hour estimate was {late:+.3f}. The measurements do not track individual neurites through time.',528,11.5,16)
    rect(42,635,528,1,HAIR)
    txt(42,665,'What the data support',15,INK,True)
    body(42,687,'Each batch comparison uses the exposed mean minus its control mean. Batches contribute equally within a line. The time supplement has one control category, shared across the two contrasts.',528,11,15)
    body(42,735,'The measurements describe four lines in culture. They do not establish BDNF secretion, a treatment effect in people or a mechanism for the difference between times.',528,10.5,14,QUIET)
    footer()
    c.save()
