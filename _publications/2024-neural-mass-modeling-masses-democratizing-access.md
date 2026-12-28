---
title: "Neural mass modeling for the masses: Democratizing access to whole-brain biophysical modeling with FastDMF"
collection: publications
date: 2024-12-01
venue: "Network Neuroscience 8(4), 1590–1612"
authors:
  - "Rubén Herzog"
  - "Pedro A. M. Mediano"
  - "Fernando E. Rosas"
  - "Andrea I. Luppi"
  - "Yonatan Sanz-Perl"
  - "Enzo Tagliazucchi"
  - "Morten L. Kringelbach"
  - "Rodrigo Cofré"
  - "Gustavo Deco"
doi: "10.1162/netn_a_00410"
paper: "https://direct.mit.edu/netn/article/8/4/1590/123888"
code: "https://gitlab.com/concog/fastdmf"
redirect_from:
  - "/publications/2023-01-01-paper-title-number-000001/"
cover: parcels
themes: [models]
fulltext: "https://pmc.ncbi.nlm.nih.gov/articles/PMC11674928/"
---

Different whole-brain computational models have been recently developed to investigate hypotheses related to brain mechanisms. Among these, the Dynamic Mean Field (DMF) model is particularly attractive, combining a biophysically realistic model that is scaled up via a mean-field approach and multimodal imaging data. However, an important barrier to the widespread usage of the DMF model is that current implementations are computationally expensive, supporting only simulations on brain parcellations that consider less than 100 brain regions. Here, we introduce an efficient and accessible implementation of the DMF model: the FastDMF. By leveraging analytical and numerical advances-including a novel estimation of the feedback inhibition control parameter and a Bayesian optimization algorithm-the FastDMF circumvents various computational bottlenecks of previous implementations, improving interpretability, performance, and memory use. Furthermore, these advances allow the FastDMF to increase the number of simulated regions by one order of magnitude, as confirmed by the good fit to fMRI data parcellated at 90 and 1,000 regions. These advances open the way to the widespread use of biophysically grounded whole-brain models for investigating the interplay between anatomy, function, and brain dynamics and to identify mechanistic explanations of recent results obtained from fine-grained neuroimaging recordings.
