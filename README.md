# Face Identity Discrimination and Spatial Frequency Analysis

**[Introduction to Cognitive Neuroscience](https://bcolabcourses.github.io/ICNSpring2025/assignments/) · University of Tehran · Spring 2025**  
Assignment 1 · Parisa Mohammadi

[Analysis notebook](scripts/HW1.ipynb) · [Full report](report.pdf) · [Figures](plots/) · [Results](results/)

How does removing fine detail or coarse structure from a face affect our ability to recognize it? I analyzed the choices and response times of 38 participants to find out.

Participants distinguished identities most reliably in **intact images**. When the face was an equal blend of two identities, all 38 participants took longer to decide, with a mean delay of **125.5 ms**.

---

## Experiment Overview

Participants saw one of seven blends of two faces and chose the identity it resembled more. The scale ran from −3 to +3, with the original faces at the endpoints and an equal blend at zero.

| Condition | Information available |
|---|---|
| Intact (IF) | Both coarse structure and fine detail |
| Low-pass (LF) | Mostly broad shapes and gradual changes in brightness |
| High-pass (HF) | Mostly edges and fine texture |

I excluded 548 trials with missing choices. I used **50,524 responses** from mixed and single-frequency blocks to compare models, then used the **25,320 responses** from single-frequency blocks to test how filtering affected perception.

---

## Results

### 1. How did choices change as one face turned into another?

I calculated how often each participant chose the second identity at each morph level. I then fitted three psychometric functions to those proportions for each face pair, frequency condition and block type.

<p align="center">
  <img src="plots/fits.png" alt="Observed choices and three fitted psychometric curves for two face pairs in mixed and single-frequency blocks" width="720">
</p>

<p align="center">
  <em>Figure 1. Participant 1’s choices for intact faces. The black dots show the observed choice proportions at each morph level. The lines show the simple logistic, cumulative Gaussian and extended logistic fits.</em>
</p>

In the upper-right panel, the participant chose Hasan on just [3 of 16 midpoint trials](results/counts.csv). The Gaussian and extended logistic curves shift to the right to follow this pattern. The simple logistic curve has its center fixed at zero.

I refitted each model by maximum likelihood and compared them using the Akaike information criterion (AIC), which penalizes extra parameters. The cumulative Gaussian had the [lowest AIC](results/models.csv) in **294 of 456 comparisons (64.5%)**.

---

### 2. Did filtering make the faces harder to distinguish?

I used the simple logistic model’s steepness parameter β to measure how sharply choices changed along the continuum. I also used the area under the receiver operating characteristic curve (AUC) to measure how well participants distinguished the two sides of the continuum.

<p align="center">
  <img src="plots/roc.png" alt="ROC curves and participant-level changes in logistic steepness and AUC for intact, low-pass and high-pass faces" width="720">
</p>

<p align="center">
  <em>Figure 2. The intact condition has the highest hit rate and the lowest false alarm rate. In the two panels on the right, each gray line follows one participant and the green line shows the group mean.</em>
</p>

| Image condition | Mean logistic β | Mean AUC |
|---|---:|---:|
| Intact | 1.953 | 0.870 |
| Low-pass | 0.865 | 0.764 |
| High-pass | 0.947 | 0.752 |

Choosing the second identity counted as a hit at positive levels and a false alarm at negative levels. I excluded the ambiguous midpoint.

With only two choices and no confidence ratings, I had one observed ROC point. Connecting it to (0, 0) and (1, 1) gives

<<<<<<< HEAD
```math
\mathrm{AUC}=\frac{1+H-F}{2}
```

where $H$ is the hit rate and $F$ is the false alarm rate.

---

### 3. Were the differences consistent across participants?

Low-pass faces had a slightly higher mean AUC, while high-pass faces had a slightly higher mean β. I tested both differences within participants.

<p align="center">
  <img src="plots/contrasts.png" alt="Mean differences and confidence intervals for 11 comparisons of logistic steepness and ROC area" width="720">
</p>

<p align="center">
  <em>Figure 3. Each point shows a mean difference and each horizontal line shows its 95% confidence interval. Green marks comparisons that remained significant after Holm correction.</em>
</p>

After [correcting for 11 comparisons](results/tests.csv) per measure, the intact faces still outperformed both filtered conditions. Neither measure showed a clear advantage for one filter over the other.

---

### 4. How much longer did an ambiguous face take to identify?

For each participant, I subtracted the median response time at the two endpoints combined from the median at the midpoint. I averaged the six differences across two face pairs and three image conditions.

<p align="center">
  <img src="plots/latency.png" alt="All 38 participants have a positive midpoint minus endpoint response-time difference, ordered from smallest to largest" width="720">
</p>

<p align="center">
  <em>Figure 4. Each bar represents one participant. All 38 midpoint delays were positive, with an average delay of 125.5 ms and a 95% confidence interval of 99.4 to 151.5 ms.</em>
</p>

Excluding responses faster than 150 ms gave a similar mean delay of 128.1 ms. Ambiguity may have slowed decisions, though practice with the original faces could also have sped up responses at the endpoints.

---

## What I Learned

- **Spatial filtering.** I learned how to test the contribution of coarse structure and fine detail to face perception by comparing each filtered image with the intact face.
- **Psychometric modeling.** I learned to tell a shift in the preferred identity from a change in sensitivity by looking at the position and steepness of a fitted curve.
- **Signal detection.** I learned why two-choice responses give only one observed ROC point and how to calculate AUC from hit and false alarm rates.
- **Experimental design.** I could not score a correct identity at the midpoint, but that same blend helped me measure how ambiguity affected decision time.

---

## Follow-up Experiment

I designed a [400-trial PsychoPy experiment](scripts/experiment.py) to compare changes in facial shape and surface appearance. The notebook estimates where the two references are equally likely to be chosen and how much the face needs to change for a participant to notice a difference.

The [stimuli](stimulus/) and [trial schedule](results/schedule.csv) are included. No participant responses are available for this phase, so the results above cover the first experiment only.

## Running the Analysis

From this project folder, use Python 3.12 and run

```bash
python -m pip install -r requirements.txt
jupyter notebook scripts/HW1.ipynb
```

Run the cells in order. The notebook reads [data/](data/) and writes figures to [plots/](plots/) and tables to [results/](results/). The saved outputs are included. Only the follow-up experiment requires PsychoPy Standalone.
=======
## 4. [fMRI Signal Processing and Analysis](fMRI-Signal-Processing-and-Analysis/)

*Can a model recover a visual response when an unrelated signal follows the timing of the task?*

The participant scans were unavailable, so I reconstructed the task schedule and **simulated the functional signals** on the MNI152 anatomical template. I gave two test regions opposite visual field preferences and fitted a general linear model (GLM) to see whether I could recover them.

<p align="center">
  <img src="fMRI-Signal-Processing-and-Analysis/plots/simulation/adjustment.png" alt="Simulated left-minus-right visual field contrast before and after adjusting for a task-correlated nuisance signal" width="720">
</p>

<p align="center">
  <em>Figure 4. The widespread red background largely disappears after adjustment. The two test regions then show the opposite responses I built into the simulation.</em>
</p>

### What I Learned

- **Timing and confounds.** I learned to model the delayed blood oxygen level-dependent (BOLD) response. Fitting the same data with and without nuisance predictors showed me how easily an unrelated signal could distort the map.
- **Spatial accuracy.** Both detected clusters covered all 33 voxels in their target regions, yet only **12.2% and 14.9%** of the clusters lay inside those regions. I learned to measure both target coverage and spread beyond the target.

---

## Running the Notebooks

I used **Python 3.12**. For example, to run the EEG project from the repository root, use

```bash
cd EEG-Signal-Processing-and-Decoding
python -m pip install -r requirements.txt
jupyter notebook scripts/HW3.ipynb
```

>>>>>>> 0021fb93d0c58e4e4b7269d6868e837cb7a12797
