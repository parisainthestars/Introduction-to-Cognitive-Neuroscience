# EEG Signal Processing and Decoding

**[Introduction to Cognitive Neuroscience](https://bcolabcourses.github.io/ICNSpring2025/assignments/HW3) · University of Tehran · Spring 2025**  
Assignment 3 · Parisa Mohammadi

[Analysis notebook](scripts/HW3.ipynb) · [Full report](report.pdf) · [Figures](plots/) · [Results](results/)

*How soon after an image appears can we tell from a person’s EEG whether they saw a face or a dollhouse?*

I analyzed EEG recordings from **10 participants** who viewed nine faces and nine dollhouses. I compared the average voltage at four electrodes with what a classifier could learn from the pattern of voltages across the scalp.

The average voltage differed between categories from **100 to 132 ms** after image onset. The classifier performed best a little later, reaching **66.3% balanced accuracy at 160–180 ms** on images it had never seen during training.

---

## Experiment Overview

I used the trigger channel to align each trial to image onset. Each *epoch* covered 500 ms before the image appeared and 1,500 ms afterward.

| Processing step | Setting |
|---|---|
| Scalp channels | 62, with average referencing |
| Sampling rate | 1,000 Hz, reduced to 250 Hz after filtering |
| Low-pass filter | Fourth-order Butterworth at 45 Hz, applied forward and backward |
| Voltage baseline | −200 ms to image onset |
| Artifact rejection | Peak-to-peak voltage of at least 200 µV on any voltage channel from −200 to 600 ms |

I excluded 17 of the 729 recorded epochs. The [712 remaining trials](results/quality.csv) included **356 face trials and 356 dollhouse trials**. I averaged trials within each participant so that everyone contributed equally to the group results.

## Results

### 1. When did the average EEG responses differ?

I calculated *event-related potentials (ERPs)* by averaging trials aligned to image onset. I used the [course electrode chart](data/EasyCap_64channel.pdf) to identify four posterior electrodes (P7, P8, PO7 and PO8), assuming the recording followed the chart’s channel order.

<p align="center">
  <img src="plots/erp.png" alt="Average EEG responses to faces and dollhouses, with the face-minus-dollhouse voltage difference on the right" width="720">
</p>

<p align="center">
  <em>Figure 1. The orange trace dips below the teal trace around 124 ms. Black dots on the right mark differences that remained significant after correction across time. Gray shading marks the 140–200 ms window.</em>
</p>

At 124 ms, the [mean voltage](results/erp.csv) was **−2.87 µV for dollhouses** and **−0.79 µV for faces**. In the later 140–200 ms window, the average difference was only 0.105 µV and was statistically inconclusive. I wanted to see whether the individual electrodes still carried information that disappeared when I averaged them together.

---

### 2. Which frequencies changed after image onset?

I used **complex Morlet wavelets** to estimate power from 6 to 42 Hz. For each trial and frequency, I compared power with its average from 300 to 100 ms before image onset. I expressed the change in decibels.

```math
\Delta P_{\mathrm{dB}}(f,t)=10\log_{10}\left(\frac{P(f,t)}{\overline{P}_{\mathrm{baseline}}(f)}\right)
```

<p align="center">
  <img src="plots/power.png" alt="Time–frequency maps for dollhouses, faces and the difference between them, with a marked point at 12 Hz and 180 ms" width="720">
</p>

<p align="center">
  <em>Figure 2. The first two panels show power relative to baseline. The right panel subtracts dollhouse power from face power. Only the point at 12 Hz and 180 ms survived correction across times and frequencies.</em>
</p>

At **12 Hz and 180 ms**, power fell below baseline for both categories. It dropped by 1.15 dB for dollhouses and 0.18 dB for faces. The positive difference in the right panel therefore reflects a *smaller drop in power for faces*.

---

### 3. Could the classifier recognize the category of a new image?

I divided each trial into **20 ms windows** and trained a nearest-centroid classifier on the 62 scalp voltages in each window. For each of nine folds, I held out one face and one dollhouse, including *every repetition of both images*. I used only the training images to standardize the channels and calculate each category’s average pattern.

<p align="center">
  <img src="plots/decoding.png" alt="Balanced accuracy over time, a matrix of training versus testing times and classification scores for different electrode groups" width="720">
</p>

<p align="center">
  <em>Figure 3. The left panel shows accuracy on held-out images, with chance at 50%. The middle panel tests whether a classifier trained at one time works at another. The right panel compares groups of electrodes.</em>
</p>

Accuracy exceeded chance in three of the 40 windows after correction for multiple comparisons.

| Time after image onset | Balanced accuracy | Adjusted p-value |
|---|---:|---:|
| **160–180 ms** | **66.3%** | **0.0117** |
| 540–560 ms | 58.7% | 0.0156 |
| 560–580 ms | 55.5% | 0.0293 |

The peak fell inside the window where the average posterior voltage showed little difference. **I could distinguish the categories from the scalp pattern even when the average voltage difference was small.** For example, a voltage increase at one electrode and a decrease at another can cancel in the average while remaining distinguishable to a classifier.

I also tested all 1,600 combinations of training and testing times. None survived correction across the full matrix, so I could not establish how long the same pattern persisted.

---

### 4. Did similar images produce similar EEG patterns?

I used **representational similarity analysis (RSA)** to compare all 153 pairs of images. For each pair, I measured how different the two scalp patterns were using one minus their Pearson correlation. I then compared the resulting matrix with a simple category model that groups faces together and dollhouses together.

<p align="center">
  <img src="plots/rdms.png" alt="Pairwise dissimilarity matrices for the category model, EEG from 140 to 200 ms and four stages of CORnet-S" width="720">
</p>

<p align="center">
  <em>Figure 4. Each row and column represents one image. The darker lower-right block in the EEG matrix shows that several faces produced similar scalp patterns. Each panel has its own color scale.</em>
</p>

The EEG patterns matched the category model most closely at **170 ms** (Spearman’s ρ = 0.248). That is the center of the [strongest decoding window](results/timecourses.csv).

### 5. Could CORnet-S explain differences between individual images?

I compared the EEG patterns with four stages of the visual neural network [CORnet-S](https://github.com/dicarlolab/CORnet). The recordings contained image IDs, but the original stimulus list was unavailable. I tested two [candidate image orders](data/image_manifest.csv), so this part of the analysis is *exploratory*.

<p align="center">
  <img src="plots/rsa.png" alt="EEG correlation with the category model and with four CORnet-S stages under two candidate image orders" width="720">
</p>

<p align="center">
  <em>Figure 5. The category model peaks at 170 ms. Several CORnet-S stages peak around the same time, raising the question of how much of the match comes from the shared face–dollhouse distinction.</em>
</p>

To test this, I shuffled image identities **within each category** 1,999 times. Each face still counted as a face, but the EEG response to one face could now be paired with the model’s response to a different face.

<p align="center">
  <img src="plots/specificity.png" alt="Excess model correlations after shuffling image identities within categories for each candidate ordering" width="720">
</p>

<p align="center">
  <em>Figure 6. Each curve shows how much the observed correlation exceeded the average correlation after shuffling. Neither candidate order showed a reliable image-specific match after correction.</em>
</p>

The clearest result was the **distinction between faces and dollhouses around 170 ms**. I could not determine which network stage best explained the response to an individual image.

---

## What I Learned

- **EEG preprocessing.** I learned to check the trigger codes and count usable trials for each participant before averaging responses.
- **Time–frequency analysis.** I learned to read a difference map alongside both baseline-corrected maps. A positive contrast can occur even when power falls in both conditions.
- **Neural decoding.** I learned to keep repeated presentations of the same image in one fold so the classifier has to generalize to unseen images.
- **Model comparison.** I learned how shuffling images within categories can separate a model’s ability to distinguish categories from its ability to explain individual images.

## Running the Analysis

From this project folder, use **Python 3.12** and run

```bash
python -m pip install -r requirements.txt
jupyter notebook scripts/HW3.ipynb
```

Run the cells in order. The notebook uses the filtered EEG epochs and precomputed model comparisons in [data/](data/), so the main analysis runs offline. It writes the figures to [plots/](plots/) and the numerical results to [results/](results/).

To repeat preprocessing from the [original recordings](https://drive.google.com/drive/folders/1s98k8tObTwOhbjXk30eyIzjKUb8ptqNt), place `sub01.mat` through `sub10.mat` in `data/`. The notebook uses each raw file in preference to its cached epochs. The optional [feature extraction script](scripts/features.py) requires PyTorch, Pillow, the candidate images and the pretrained CORnet-S weights.
