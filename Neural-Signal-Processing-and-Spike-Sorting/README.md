# Neural Signal Processing and Spike Sorting

**[Introduction to Cognitive Neuroscience](https://bcolabcourses.github.io/ICNSpring2025/assignments/) · University of Tehran · Spring 2025**  
Assignment 2 · Parisa Mohammadi

[Analysis notebook](scripts/HW2.ipynb) · [Full report](report.pdf) · [Figures](plots/) · [Results](results/)

*If two groups of spike waveforms look different, how can we tell whether they came from two different neurons?*

I filtered an extracellular voltage recording, detected candidate spikes and grouped them by waveform shape. The clearest separation gave me two clusters, but the timing of the events made me question whether either cluster represented a single neuron.

In a separate *closed-loop experiment*, I studied whether firing rates increased as an algorithm used neural responses to select new images.

---

## 1. Detecting Spikes in a Voltage Recording

The recording contained almost 40 minutes of voltage samples collected at 30 kHz. I applied a **seventh-order Butterworth high-pass filter at 300 Hz** to reduce slow fluctuations. I filtered in both directions to avoid shifting the peaks in time.

<p align="center">
  <img src="plots/trace.png" alt="Full voltage recording, amplitude histogram and the same 40 ms segment before and after high-pass filtering" width="720">
</p>

<p align="center">
  <em>Figure 1. The bottom panels show the same 40 ms of voltage before and after filtering. The dashed line marks the threshold used to detect positive peaks.</em>
</p>

A few large transients stood out in the raw signal. To keep them from setting the detection threshold for the entire recording, I estimated the noise level from the *median absolute amplitude* of the filtered signal.

```math
\widehat{\sigma}_n=\frac{\mathrm{median}(|x|)}{0.6745},
\qquad \theta=5\widehat{\sigma}_n
```

| Threshold rule | Cutoff in recorded units | Peaks detected |
|---|---:|---:|
| Five times the estimated noise level | 135.33 | **16,731** |
| 90% of the largest positive amplitude | 3,272.87 | **1** |

I kept the first threshold and extracted 2 ms on either side of each peak. Including the peak itself, each waveform contained 121 samples.

---

## 2. Sorting Waveforms with PCA and K-Means

I used **principal component analysis (PCA)** to represent each waveform with three numbers. The first three components captured **58.98% of the waveform variance**. I then ran K-means with two to six clusters and compared the *silhouette scores*.

<p align="center">
  <img src="plots/waveforms.png" alt="Detected waveforms aligned at their positive peaks and the average waveform for each of two PCA clusters" width="720">
</p>

<p align="center">
  <em>Figure 2. The two-cluster solution had the highest silhouette score (0.856). The smaller group, shown in orange, has a deep trough followed by a large rebound after the alignment point.</em>
</p>

The two [clusters](plots/pca.png) contained **16,583 and 148 events**. The smaller group caught my attention because its largest voltage change occurred well after the positive peak I used for alignment. I checked how much time passed between successive detections in each group.

<p align="center">
  <img src="plots/diagnostics.png" alt="Within-cluster time intervals, peak amplitudes across the session and the number of events retained at different thresholds" width="720">
</p>

<p align="center">
  <em>Figure 3. In the first cluster, 46.5% of successive detections were less than 1 ms apart. In the second cluster, that fraction reached 72.8%.</em>
</p>

A neuron needs time to recover after firing. So many closely spaced events made it **difficult to interpret either cluster as a single neuron**. One possible explanation is that the detector picked up *multiple peaks from the same transient*.

---

## 3. How Much Did the Sorting Method Matter?

I repeated K-means on a two-dimensional t-SNE representation of the same waveforms. This time the silhouette score favored **three clusters**.

<p align="center">
  <img src="plots/embedding.png" alt="K-means partitions of the t-SNE embedding for two to six clusters, with a comparison of PCA and t-SNE silhouette scores" width="720">
</p>

<p align="center">
  <em>Figure 4. Each point represents one waveform. The last panel shows how the preferred number of clusters changes when I switch from PCA to t-SNE.</em>
</p>

The *adjusted Rand index* between the two [sets of assignments](results/detections.csv) was **0.0018**, indicating almost no agreement beyond chance. The event times stayed the same, so changing the representation could not resolve duplicate detections.

I also implemented a second detector in Python based on [ROSS](https://github.com/ramintoosi/ROSS). It used a **300–3,000 Hz bandpass filter**, negative peaks and a minimum separation of 20 samples. It found [25,758 events](results/ross.csv). Because I changed several settings at once and had no reference spike times, the higher count alone could not tell me which detector was more accurate.

[Mean waveforms](plots/templates.png) · [Denoising and re-sorting](plots/sorting.png) · [Cluster stability over time](plots/lifetime.png)

---

## 4. Did Image Optimization Increase Neural Responses?

In a separate recording, I compared responses to optimized images with responses to natural reference images across 205 complete blocks. I measured firing from **70 to 200 ms after image onset** and used the **first 60 ms** as an early comparison window.

<p align="center">
  <img src="plots/evolution.png" alt="Raw and early-window-corrected firing rates for optimized and reference images, followed by differences between the two conditions" width="720">
</p>

<p align="center">
  <em>Figure 5. Raw firing rates rose for both optimized images (main) and reference images (aux). The middle panel shows how much of that rise disappears after subtracting early activity.</em>
</p>

| Mean firing rate | First 20 blocks | Last 20 blocks |
|---|---:|---:|
| Optimized images | 43.047 spikes/s | 57.368 spikes/s |
| Reference images | 49.019 spikes/s | 61.440 spikes/s |
| Optimized images, early activity subtracted | 3.125 spikes/s | 0.975 spikes/s |

The [time courses](plots/timing.png) helped explain the difference. Activity was already higher near image onset in the last 20 blocks. After I subtracted that early activity, the [estimated trend](results/trends.csv) for optimized images was **close to zero**. Firing increased during this session, but *how much of the increase came from image optimization remains uncertain*.

---

## What I Learned

- **Filtering and detection.** I learned how a single extreme voltage value can make a threshold based on the maximum miss almost every candidate spike.
- **Spike sorting.** I learned to check both waveform shape and the time between events before interpreting a cluster as a neuron.
- **Dimensionality reduction.** I learned to compare which events stayed together across PCA and t-SNE, even when both plots showed distinct groups.
- **Experimental controls.** I learned to check whether a change in firing also appeared in the reference trials or outside the response window.

## Running the Analysis

The saved notebook includes the plots and outputs. To rerun the analysis, place `singleIT.mat` and `cl_data.mat` in `data/`. From this project folder, use **Python 3.12** and run

```bash
python -m pip install -r requirements.txt
jupyter notebook scripts/HW2.ipynb
```

Run the cells in order. The full t-SNE calculation may take several minutes and requires several GB of memory.

The [report](report.pdf) also derives when a *peristimulus time histogram (PSTH)* preserves the information needed to estimate firing rates. The notebook includes code for spike validation, category decoding and phase–amplitude coupling. The required reference times, population recordings and stimulus labels were unavailable, so those sections have **no experimental results**.
