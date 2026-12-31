// ImageJ 1 / Fiji | Teaching control ONLY. No microscopy data are read.
// Use a new Fiji session with no open images or unsaved Results.
if (nImages > 0 || nResults > 0)
    exit("Please use a fresh session. Save your work first; no images or results should be open.");
newImage("SYNTHETIC - threshold exercise only", "8-bit black", 240, 64, 1);
run("Set Scale...", "distance=0 known=0 pixel=1 unit=pixel");
for (s=0; s<9; s++) {
    x=24+s*24;
    intensity=220;
    if (s>=6) intensity=130;
    for (dx=-1; dx<=1; dx++)
        for (dy=-1; dy<=1; dy++)
            setPixel(x+dx,32+dy,intensity);
}
setPixel(8,6,220);
setPixel(230,50,220);
updateDisplay();
print("SYNTHETIC only | 200 pixel test line at 0.10 um/px | length = 20 um");
print("Threshold   minimum area (px^2)   objects   objects/um   expected");
check(100,4,9);
check(160,4,6);
check(100,1,11);
resetThreshold();
makeLine(20,32,220,32);
print("Counts refer to the full artificial field, not a traced neurite.");
print("The line is a reference length. No data were added to the study.");
function check(low,minimum,expected) {
    setThreshold(low,255);
    run("Analyze Particles...", "size="+minimum+"-Infinity show=Nothing display clear");
    observed=nResults;
    print(low+"    "+minimum+"    "+observed+"    "+d2s(observed/20,2)+"    "+expected);
    if (observed!=expected) exit("Check spatial calibration, settings and Results before continuing.");
}
