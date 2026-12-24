# fMRI Signal Processing and Analysis

**[Introduction to Cognitive Neuroscience](https://bcolabcourses.github.io/ICNSpring2025/assignments/HW4) · University of Tehran · Spring 2025**  
Assignment 4 · Parisa Mohammadi

[Analysis notebook](scripts/HW4.ipynb) · [Full report](report.pdf) · [Figures](plots/simulation/) · [Results](results/simulation/)

*Can an fMRI analysis recover which side of the brain responds to a visual stimulus when noise follows the timing of the task?*

I reconstructed a visual field experiment and tested whether a **general linear model (GLM)** could recover two responses I placed on opposite sides of the brain. Before I accounted for the noise, much of the image appeared to respond more strongly to the left visual field. After adjustment, each region responded more strongly to the visual field on the opposite side, as I had programmed it to do.

> **Data note**  
> The course materials provided the task timing but no participant scans. I used the MNI152 anatomical template and simulated all functional signals. The maps below show how the analysis performed on known inputs. They cannot establish a participant’s activation pattern.

---

## Experiment Overview

The assignment focused on the *lateral geniculate nucleus (LGN)*, a structure involved in relaying visual information to the cortex. To test the analysis, I placed a small spherical region on each side of the template and simulated a stronger response to the **opposite visual field** in each one.

<p align="center">
  <img src="plots/simulation/anatomy.png" alt="Middle axial slice of the MNI152 anatomical template at slice index 47" width="320">
</p>

<p align="center">
  <em>Figure 1. I used this middle slice of the MNI152 template to check image orientation before displaying the functional maps.</em>
</p>

| Parameter | Setting |
|---|---|
| Run duration | 5 minutes, with 120 volumes |
| Repetition time (TR) | 2.5 seconds |
| Stimulus sequence | Alternating left and right visual fields in 13-second blocks |
| First stimulus onset | 8.25 seconds |
| Test regions | Two spheres, each with a 4 mm radius and 33 voxels |
| Spatial smoothing | 5 mm full width at half maximum |
| Simulation seed | 509 |

## Results

### 1. How did stimulus timing affect the predicted signal?

The first stimulus appeared **8.25 seconds** into the run, between two scans. The first volume labeled “left” began at **10 seconds**. Using that label as the onset would have shifted the stimulus by 1.75 seconds, so I kept the [exact event times](results/simulation/events_exact.csv) for fitting and the [volume labels](results/simulation/events_by_volume.csv) for comparison.

<p align="center">
  <img src="plots/simulation/timing.png" alt="Alternating visual field blocks above two predicted left-minus-right signals from the Glover and SPM response functions" width="720">
</p>

<p align="center">
  <em>Figure 2. The upper panel shows which visual field was stimulated at each scan. The lower panel shows how the Glover and SPM models turn the same schedule into two different predicted responses.</em>
</p>

The *blood oxygen level-dependent (BOLD)* signal changes gradually after a stimulus appears. I modeled that delay by convolving each visual field’s stimulus sequence with a **hemodynamic response function (HRF)**.

---

### 2. How did I build the design matrix?

I compared four ways of modeling the hemodynamic response and slow signal drift. Each design included a predictor for each visual field, with rest as the reference condition.

<p align="center">
  <img src="plots/simulation/designs.png" alt="Four design matrices comparing Glover and SPM responses, cosine and polynomial drift, and added response derivatives" width="720">
</p>

<p align="center">
  <em>Figure 3. Each row shows one predictor over the five-minute run. The lower-right design adds predictors that let the response vary in timing and width.</em>
</p>

All four [design matrices](results/simulation/design_metrics.csv) had full column rank. Adding derivatives made the model more flexible, but the condition number rose from **18.14 to 54.11**. The higher value means small changes in the signal can have a larger effect on the estimated coefficients.

I used the Glover response to generate the simulation. That choice helps explain why Glover recovered stronger contrasts than SPM in the [model comparison](results/simulation/fit_comparison.csv). A comparison on measured data could give a different result.

---

### 3. What happened when noise followed the task?

I added a widespread signal that varied with the left-field predictor. I then fitted the same voxel-wise GLM twice, first without nuisance predictors and then with **13 nuisance predictors**, including simulated motion and tissue signals.

```math
y = X_{\mathrm{task}}\beta + D\gamma + C\eta + \varepsilon
```

Here, $y$ is the BOLD time series at one voxel. The three terms model the task response, slow drift and nuisance signals. I used an *AR(1) noise model* to account for correlation between successive measurements.

<p align="center">
  <img src="plots/simulation/adjustment.png" alt="Simulated left-minus-right z-score maps before and after nuisance adjustment, showing a widespread red background disappearing after adjustment" width="720">
</p>

<p align="center">
  <em>Figure 4. Before adjustment, the left-field contrast is positive across much of the image. After adjustment, the background is closer to zero and the two simulated regions stand out in opposite colors.</em>
</p>

| Visual field contrast | Voxels before adjustment | Voxels after adjustment |
|---|---:|---:|
| Left greater than right | 20,512 | 773 |
| Right greater than left | 20 | 728 |

The [voxel counts](results/simulation/contrasts.csv) use **z ≥ 1.96** as a display threshold, without correction for multiple comparisons. The more useful check was whether the adjusted model recovered the response I had assigned to each region.

---

### 4. Did the model recover both visual field responses?

I subtracted the right-field coefficient from the left-field coefficient, then reversed the subtraction. Before thresholding, I checked that the two maps were equal in magnitude and opposite in sign.

<p align="center">
  <img src="plots/simulation/overlays.png" alt="Left and right visual field contrasts overlaid on mean simulated BOLD images and the resampled anatomical template" width="720">
</p>

<p align="center">
  <em>Figure 5. The left-field contrast highlights the right test region, and the right-field contrast highlights the left test region. The top row uses the mean functional image as the background and the bottom row uses the anatomical template.</em>
</p>

Both clusters covered **all 33 voxels** in their target regions. The [overlap analysis](results/simulation/overlap.csv) also showed how far they extended beyond those regions.

| Visual field contrast | Target region | Cluster size | Share inside the target |
|---|---|---:|---:|
| Left greater than right | Right | 270 voxels | 12.2% |
| Right greater than left | Left | 222 voxels | 14.9% |

This was the result I found most useful. The model found every target voxel, yet *most of each cluster lay outside the target*. Measuring both quantities gave me a clearer picture of spatial precision.

---

### 5. Could the model recover a reversal in stimulus preference?

For the bonus task, I simulated a second run with **250 volumes** and three stimulus conditions labeled Canio, Magno and Parvo. I set the left region to respond more strongly to Magno than Parvo and reversed that preference in the right region.

<p align="center">
  <img src="plots/simulation/bonus.png" alt="Three stimulus contrasts in each test region, with the Magno-minus-Parvo contrast positive on the left and negative on the right" width="720">
</p>

<p align="center">
  <em>Figure 6. The last column shows the reversal I built into the simulation. The mean Magno-minus-Parvo z-score was +10.00 in the left region and −11.10 in the right region.</em>
</p>

The signs matched the simulated preferences in [all six comparisons](results/simulation/bonus.csv). This checked the contrast weights and the masks. The two spheres have no internal layers, so these results cannot identify LGN layers.

I used the [25-second block sequence](results/simulation/bonus_events.csv), which puts the first Magno onset at 50 seconds. The starter notebook also mentions 32 seconds. A participant analysis would need the original event log to resolve that discrepancy.

---

## What I Learned

- **Signal timing.** I learned to keep stimulus times separate from scan times when an event starts between two volumes.
- **Model design.** I learned how the choice of HRF changes the predicted signal and how additional predictors affect the stability of a fit.
- **Confound adjustment.** I learned how a signal correlated with the task can produce a widespread response in a contrast map.
- **Spatial accuracy.** I learned to check both how much of a target I recovered and how much of the detected cluster fell outside it.

## Running the Analysis

From this project folder, use **Python 3.12** and run

```bash
python -m pip install -r requirements.txt
jupyter notebook scripts/HW4.ipynb
```

Leave `mode='simulation'` in the first code cell and run the cells in order. The notebook uses Nilearn’s MNI152 template and a fixed random seed. It saves the figures in [plots/simulation/](plots/simulation/) and the CSV tables and NIfTI maps in [results/simulation/](results/simulation/).

The saved outputs are included. The optional `subject` mode requires participant scans, confound files and aligned LGN masks for the bilateral analysis.
