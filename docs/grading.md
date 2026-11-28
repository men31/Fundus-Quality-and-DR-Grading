# Diabetic retinopathy grading

The grading component assigns a fundus image to one of five classes: **no DR, mild, moderate, severe, or proliferative DR**.

## Dataset and training approach

The thesis uses the labeled APTOS 2019 dataset, divided into **2,200 training**, **731 validation**, and **731 test** images. This test subset comes from the labeled data, not the unlabeled competition test set.

The method combines a Swin Transformer backbone with a fully connected classifier. Experiments examine augmentation, SMOTE oversampling, loss functions, sampling, and fine-tuning.

<figure markdown="span">
![APTOS severity distribution: class zero about 49 percent, class one 10 percent, class two 27 percent, class three 5 percent, and class four 8 percent.](assets/figures/aptos-distribution.png)
<figcaption>Class distribution reproduced from the thesis. The plotted values are proportions, despite the original axis label “Count.” No DR is the largest class; severe and proliferative DR have fewer examples.</figcaption>
</figure>

## Reported performance

| Accuracy | Macro F1 | Quadratic weighted kappa |
| ---: | ---: | ---: |
| **0.845** | **0.693** | **0.903** |

Macro F1 gives equal weight to each class. Quadratic weighted kappa measures agreement while weighting disagreements by their distance on the severity scale.

<figure markdown="span">
![Five-class confusion matrix: diagonal counts are 356, 59, 162, 15, and 26. Many severe and proliferative cases are assigned to other classes.](assets/figures/grading-confusion-matrix.png)
<figcaption>Confusion matrix reproduced from the thesis. Rows are reference classes and columns are predicted classes. Classes 0–4 correspond to no DR, mild, moderate, severe, and proliferative DR.</figcaption>
</figure>

## Performance across severity levels

| Class | Precision | Recall | F1 | Test images |
| --- | ---: | ---: | ---: | ---: |
| No DR | 1.000 | 0.986 | 0.993 | 361 |
| Mild | 0.615 | 0.793 | 0.694 | 74 |
| Moderate | 0.757 | 0.814 | 0.785 | 199 |
| Severe | 0.441 | 0.395 | 0.412 | 38 |
| Proliferative | 0.839 | 0.441 | 0.578 | 59 |

Values are transcribed from the thesis classification table. The original figure and table are preserved as reported; their rounded values are not recalculated here.

## Limitations and next steps

Severe DR has the lowest reported F1 score. Proliferative DR recall is also limited, so the aggregate scores do not describe equal performance across classes.

The thesis identifies broader dataset collection and evaluation across hospitals as future work. The reported grading experiment uses one dataset and does not establish clinical readiness or a controlled comparison with ophthalmologists.

*Source: thesis Chapters 3–5. Results are reported from the thesis, not independently reproduced here.*

[Read the thesis or explore the grading code](resources.md)
