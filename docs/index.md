---
hide:
  - toc
---

<div class="research-hero" markdown>

:material-eye-outline: **MEDICAL IMAGING · MASTER'S RESEARCH**
{ .hero-kicker }

# Fundus Quality & DR Grading

Image suitability screening and diabetic retinopathy grading from retinal fundus images.
{ .intro }

**Rapeephat Yodsungnoen** · Master's thesis · Suranaree University of Technology · Academic year 2024
{ .byline }

This research studies two related tasks: identifying fundus images suitable for analysis and classifying diabetic retinopathy (DR) into five severity levels. The thesis brings these tasks together within an end-to-end research framework.

[Explore image screening](screening.md){ .md-button .md-button--primary }
[Explore DR grading](grading.md){ .md-button }

[:material-file-pdf-box: Read the full thesis](assets/thesis.pdf){ .thesis-link }

</div>

<figure markdown="span">
![Six fundus images showing optic disc and macula predictions alongside reference locations.](assets/figures/landmark-detection.png)
<figcaption>Landmark detection examples from the thesis, using the IDRiD dataset. The top row shows successful predictions; the bottom row shows failure cases. Crosses mark predictions and dots mark reference locations. Green indicates the optic disc; red indicates the macula.</figcaption>
</figure>

## Two research components

<div class="grid cards" markdown>

-   :material-eye-check-outline:{ .lg .card-icon } **Image suitability screening**

    ---

    Locate the optic disc and macula using template matching, then assess image suitability using anatomical rules or machine-learning classifiers.

    [Method and visual examples](screening.md)

-   :material-brain:{ .lg .card-icon } **Diabetic retinopathy grading**

    ---

    Study a Swin Transformer classifier, augmentation, oversampling, and fine-tuning on the APTOS 2019 dataset.

    [Experiments and results](grading.md)

</div>

## Selected thesis results

| Task | Evaluation context | Reported result |
| --- | --- | --- |
| Image suitability screening | Private-data study | Recall **0.906**, FDR **0.065** |
| Five-class DR grading | APTOS 2019; 731-image test subset | Macro F1 **0.693**, QWK **0.903** |

The screening recall meets the thesis target of 0.900; the false discovery rate exceeds the target maximum of 0.050. Grading performance varies across severity classes, with lower scores for severe and proliferative DR.

!!! info "Reading the results"

    These are **thesis-reported results**, not new experimental runs. The two components were evaluated separately; the scores are not a joint clinical evaluation of the full framework.

## Read the full work

The thesis contains the methodology, ablation studies, complete results, and references. The implementation repositories provide the screening and grading code.

[Thesis and implementation repositories](resources.md)
