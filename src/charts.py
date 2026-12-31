"""Publication figures based on the released line and batch contrasts."""
import csv
from pathlib import Path
import matplotlib as mpl
mpl.use("Agg")
from matplotlib import pyplot as plt
from matplotlib.patches import Rectangle

INK = "#103436"
TEAL = "#00766C"
OLIVE = "#BEDB68"
MIST = "#EDF6F2"
QUIET = "#476469"
HAIR = "#D6E5E1"
AMBER = "#A7451B"
PAPER = "#FFFFFF"


def rows(folder, name):
    with (Path(folder) / (name + ".csv")).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def canvas(height):
    fig = plt.figure(figsize=(12, height / 100), facecolor=PAPER)
    ax = fig.add_axes([0, 0, 1, 1], xlim=(0, 1200), ylim=(height, 0))
    ax.axis("off")
    return fig, ax


def label(ax, x, y, s, size=15, color=INK, bold=False, ha="left"):
    return ax.text(x, y, s, ha=ha, va="center", color=color, fontsize=size,
                   weight="bold" if bold else "normal", family="DejaVu Sans")


def rule(ax, x, y, x2, y2, color=HAIR, width=1):
    ax.plot([x, x2], [y, y2], color=color, lw=width, solid_capstyle="round", zorder=1)


def save(fig, dest):
    fig.savefig(dest, dpi=175, facecolor=PAPER, metadata={"Software":"BDNF data reanalysis"})
    plt.close(fig)


def lines_chart(results, path):
    donors = rows(results, "donors")
    batches = rows(results, "batches")
    estimates = [float(row["delta"]) for row in donors]
    fig, ax = canvas(530)
    label(ax, 36, 43, "24 hours after psilocin exposure", 23, INK, True)
    label(ax, 36, 85, "Difference from control in BDNF-positive particles per µm", 15, QUIET)
    ax.scatter(790, 45, s=110, facecolors=PAPER, edgecolors=TEAL, linewidth=2.1)
    label(ax, 811, 45, "Batch", 14)
    ax.scatter(930, 45, marker="D", s=115, color=INK)
    label(ax, 952, 45, "Line mean", 14)
    rule(ax, 36, 119, 1164, 119)
    x = lambda v: 264 + 288 * v
    label(ax, 36, 150, "Donor line", 14, QUIET, True)
    label(ax, 1160, 150, "Mean", 14, QUIET, True, "right")
    for value in (0, .5, 1, 1.5, 2, 2.5):
        label(ax, x(value), 150, f"{value:g}", 14, QUIET, False, "center")
        rule(ax, x(value), 174, x(value), 442, QUIET if value==0 else HAIR, 1.2 if value==0 else .8)
    for i,d in enumerate(donors):
        line = d["line"]
        pts = sorted(float(t["delta"]) for t in batches if t["line"] == line and t["delta"])
        y = 208 + i*67
        label(ax, 36, y-6, "Line " + line, 16, INK, True)
        label(ax, 36, y+18, str(len(pts)) + (" batches" if len(pts)!=1 else " batch"), 12, QUIET)
        rule(ax, 222, y, 1008, y)
        # Vertically displace neighbouring symbols, never their measured x coordinate.
        lanes = []
        for v in pts:
            for lane in ((-15, 15, 0) if len(pts) > 1 and abs(x(v) - x(estimates[i])) < 21 else (0, -18, 18)):
                if all(abs(x(v)-px)>24 or abs(lane-py)>=15 for px,py in lanes):
                    break
            lanes.append((x(v),lane))
            ax.scatter(x(v), y+lane, s=105, facecolors=PAPER, edgecolors=TEAL,
                       linewidth=2.1, zorder=4)
        avg=estimates[i]
        if len(pts)==1:
            ax.scatter(x(avg), y, s=330, facecolors=PAPER, edgecolors=TEAL, linewidth=2.0, zorder=4)
        ax.scatter(x(avg), y, marker="D", s=122, color=INK, edgecolors=PAPER, linewidth=.8, zorder=5)
        label(ax, 1160, y, f"{avg:+.3f}", 16, TEAL, True, "right")
    ax.add_patch(Rectangle((22,457),1156,62,color=MIST,ec="none"))
    label(ax, 36,488,"Mean across four equally weighted donor lines",16,INK,True)
    label(ax,1160,488,f"{sum(estimates)/len(estimates):+.3f}",19,TEAL,True,"right")
    save(fig,path)


def time_chart(results, path):
    steps = rows(results, "coverage_steps")
    fig, ax = canvas(472)
    label(ax, 36, 43, "Which batches contribute at 48 hours?", 23, INK, True)
    label(ax, 36, 84, "Difference from control in BDNF-positive particles per µm", 15, QUIET)
    rule(ax, 36, 117, 1164, 117)
    names=["All matched batches", "Lines also seen at 48 h", "Batches at both times", "Batches at both times"]
    xx = lambda v: 506 + 510 * v
    ax.add_patch(Rectangle((18,294),1164,159,facecolor=MIST,ec="none",zorder=0))
    for tick in (0,.25,.50,.75,1):
        rule(ax, xx(tick), 168, xx(tick), 439, HAIR, 1.1)
        label(ax, xx(tick),146, str(tick).rstrip('0').rstrip('.') if tick else '0',13,QUIET,ha="center")
    label(ax, 36, 146, "Time", 14, QUIET, True)
    label(ax, 147,146, "Sample", 14, QUIET, True)
    label(ax, 1160,146,"Difference", 14, QUIET, True, "right")
    for i,d in enumerate(steps):
        y=[201,268,338,411][i]
        value = float(d["delta"])
        col=[QUIET,QUIET,TEAL,AMBER][i]
        label(ax,36,y,"48 h" if i==3 else "24 h",16,col,True)
        label(ax,147,y-9,names[i],14,INK,True)
        label(ax,147,y+16,f'{d["donors"]} lines  /  {d["matched_batches"]} batches',13,QUIET)
        ax.add_patch(Rectangle((xx(0),y-9),xx(value)-xx(0),18,facecolor=col,edgecolor="none",zorder=3))
        label(ax,1160,y,f"{value:+.3f}",16,col,True,"right")
    save(fig,path)


def plots(results, figures):
    figures.mkdir(exist_ok=True)
    lines_chart(results, figures / "donor-lines.png")
    time_chart(results, figures / "batch-coverage.png")
