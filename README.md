# Introduction to Cognitive Neuroscience

**University of Tehran · Spring 2025**  
Parisa Mohammadi · [Course website](https://bcolabcourses.github.io/ICNSpring2025/) · [Assignments](https://bcolabcourses.github.io/ICNSpring2025/assignments/)

*What can we learn about visual perception from a person’s choices, the timing of neural spikes, or a pattern of activity across the brain?*

In these four projects, I used **signal processing and statistical modeling** to study visual perception at different scales. I started with decisions about faces, then worked with extracellular voltage recordings, scalp EEG and simulated fMRI signals.

## Course Projects

Each project folder contains a detailed README, a Jupyter notebook with saved outputs, a report and the original plots.

| Assignment | Project folder | Notebook | Report |
|---|---|---|---|
| 1 | [Face Recognition and Spatial Frequency Analysis](Face-Recognition-and-Spatial-Frequency-Analysis/) | [HW1](Face-Recognition-and-Spatial-Frequency-Analysis/scripts/HW1.ipynb) | [PDF](Face-Recognition-and-Spatial-Frequency-Analysis/report.pdf) |
| 2 | [Neural Signal Processing and Spike Sorting](Neural-Signal-Processing-and-Spike-Sorting/) | [HW2](Neural-Signal-Processing-and-Spike-Sorting/scripts/HW2.ipynb) | [PDF](Neural-Signal-Processing-and-Spike-Sorting/report.pdf) |
| 3 | [EEG Signal Processing and Decoding](EEG-Signal-Processing-and-Decoding/) | [HW3](EEG-Signal-Processing-and-Decoding/scripts/HW3.ipynb) | [PDF](EEG-Signal-Processing-and-Decoding/report.pdf) |
| 4 | [fMRI Signal Processing and Analysis](fMRI-Signal-Processing-and-Analysis/) | [HW4](fMRI-Signal-Processing-and-Analysis/scripts/HW4.ipynb) | [PDF](fMRI-Signal-Processing-and-Analysis/report.pdf) |

---

## 1. [Face Recognition and Spatial Frequency Analysis](Face-Recognition-and-Spatial-Frequency-Analysis/)

*How much do we rely on fine details and broad shapes to tell two faces apart?*

I analyzed the choices and response times of **38 participants** who viewed blends of two faces. I fitted psychometric curves and used signal detection theory to compare performance on intact, low-pass and high-pass images.

<p align="center">
  <img src="Face-Recognition-and-Spatial-Frequency-Analysis/plots/roc.png" alt="ROC curves, psychometric steepness and area under the ROC curve for intact, low-pass and high-pass faces" width="720">
</p>

<p align="center">
  <em>Figure 1. Participants distinguished identities most reliably in intact images (IF). Mean area under the ROC curve fell from 0.870 for intact faces to 0.764 for low-pass (LF) and 0.752 for high-pass (HF) faces.</em>
</p>

### What I Learned

- **Psychometric modeling.** I learned to distinguish two features of a fitted curve. Its midpoint tells me where a participant tends to switch identities, and its steepness tells me how abruptly that choice changes.
- **Decision time.** An equal blend had no correct identity, so I excluded it from the ROC analysis. It was still useful for studying ambiguity. All 38 participants took longer to decide when they saw the equal blend, with a mean delay of **125.5 ms** compared with the original faces.

---

## 2. [Neural Signal Processing and Spike Sorting](Neural-Signal-Processing-and-Spike-Sorting/)

*If two groups of waveforms look different, did they come from different neurons?*

I filtered an extracellular voltage recording sampled at **30 kHz** and detected 16,731 candidate spikes. I grouped the waveforms using K-means and compared the results from principal component analysis (PCA) and t-SNE.

<p align="center">
  <img src="Neural-Signal-Processing-and-Spike-Sorting/plots/waveforms.png" alt="Candidate spikes aligned at their positive peaks and the mean waveform of each of two PCA clusters" width="720">
</p>

<p align="center">
  <em>Figure 2. The smaller cluster, shown in orange, has a pronounced trough and rebound after the alignment point. That shape prompted me to check whether the detector had picked up several peaks from the same event.</em>
</p>

### What I Learned

- **Spike detection.** A threshold based on the largest voltage excursion retained only one event. I learned to estimate the noise level from the median absolute amplitude so that extreme values had less influence.
- **Cluster validation.** In the two PCA clusters, **46.5% and 72.8%** of successive detections were less than 1 ms apart. Checking these intervals made me question whether either cluster represented a single neuron, despite the clear difference in waveform shape.

---

## 3. [EEG Signal Processing and Decoding](EEG-Signal-Processing-and-Decoding/)

*How soon can an EEG pattern tell us whether someone saw a face or a dollhouse?*

I analyzed **712 trials from 10 participants**. I compared event-related potentials, measured changes in frequency content with Morlet wavelets and trained a classifier on voltage patterns across 62 scalp electrodes.

<p align="center">
  <img src="EEG-Signal-Processing-and-Decoding/plots/decoding.png" alt="EEG decoding accuracy over time, generalization across time windows and performance by electrode group" width="720">
</p>

<p align="center">
  <em>Figure 3. The classifier reached 66.3% balanced accuracy on unseen images at 160–180 ms after image onset. The dashed line in the left panel marks chance performance at 50%.</em>
</p>

### What I Learned

- **Neural decoding.** The average voltage at four posterior electrodes differed between categories at **100–132 ms**. Decoding peaked later, when the average difference was small. I learned how averaging across electrodes can hide information in the spatial pattern.
- **Testing generalization.** I kept every repetition of a test image out of training. This let me ask whether the classifier could recognize a category in an image it had never seen.

---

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

I used **Python 3.12** and **Jupyter**. Each folder has its own `requirements.txt` and setup instructions. For example, to run the EEG project from the repository root, use

```bash
cd EEG-Signal-Processing-and-Decoding
python -m pip install -r requirements.txt
jupyter notebook scripts/HW3.ipynb
```

All four notebooks include saved outputs. Rerunning the spike sorting project requires the [original recordings](Neural-Signal-Processing-and-Spike-Sorting/data/). The EEG notebook uses cached epochs, and the fMRI notebook runs in *simulation mode* by default.
