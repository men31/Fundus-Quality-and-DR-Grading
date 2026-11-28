# Image suitability screening

The screening component asks whether a fundus image contains the anatomical information needed for subsequent analysis. Here, a **positive** image means medically suitable; it does not mean that diabetic retinopathy is present.

## Locate the retinal landmarks

The method uses reference templates to locate the **optic disc** and **macula**. An optic-disc-guided region of interest narrows the macula search to an anatomically plausible area.

<figure markdown="span">
![Fundus images from two eyes beside the restricted regions used to search for the macula.](assets/figures/macula-roi.png)
<figcaption>Region-of-interest examples reproduced from the thesis. Each row pairs the fundus image with its restricted search region. The original figure is shown without changing its annotations.</figcaption>
</figure>

The detected landmarks then support two approaches:

=== "Anatomical rules"

    **Rule-based screening** assesses whether the landmarks lie within the specified acceptance regions.

=== "Machine learning"

    **Machine-learning screening** classifies suitability using extracted image and landmark features.

## Screening results

The methodology describes datasets from Maharaj Nakhon Ratchasima Hospital (428 images) and Suranaree University of Technology Hospital (610 images).

| Metric | Proposed method | Thesis target |
| --- | ---: | ---: |
| Accuracy | 0.881 | — |
| Precision | 0.935 | 0.950 |
| Recall | 0.906 | 0.900 |
| False discovery rate | 0.065 | 0.050 |

Recall measures the proportion of suitable images retained. False discovery rate measures the proportion of unsuitable images among those accepted. Recall meets the stated target; precision and FDR do not. The summary table does not specify a hospital-specific split.

## Landmark localization results

| Landmark | Euclidean error | AP at IoU 0.50 |
| --- | ---: | ---: |
| Optic disc | 19.9 pixels | 0.938 |
| Macula | 20.3 pixels | 0.847 |

These IDRiD results use the thesis preprocessing resolution of 1280 × 1280 pixels. The detection evaluation includes generated background negatives, a different setting from screening real unsuitable images.

## Where the method struggles

The thesis reports failures when bright lesions resemble the optic disc or dark regions resemble the macula. An incorrect optic disc prediction can also misdirect the macula search. Cross-hospital screening results differ from the summary scores, indicating sensitivity to the evaluation dataset.

For example, the rule-based transfer results report recall / FDR of **0.821 / 0.242** for Maharaj to SUTH and **0.725 / 0.068** for the reverse direction.

*Source: thesis Chapters 3–4. Results are reported from the thesis, not independently reproduced here.*

[Read the thesis or explore the screening code](resources.md)
