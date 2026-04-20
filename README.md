# Our Project: Generating Images from Brain EEG Signals

## About
Our project generates high-quality images directly from EEG signals.

This repository provides the code and setup steps used to reproduce the method and run training and inference pipelines.

## Method Summary
Our project combines:
- Temporal masked signal modeling to pre-train an EEG encoder.
- A diffusion-based image generation pipeline.
- Additional supervision from CLIP image embeddings to align EEG, text, and image representation spaces.

These design choices help address noisy signals, limited paired data, and subject variability.



## Required Data And Checkpoints
The folders datasets and pretrains are not included in this repository.

Download EEG datasets and ImageNet subnet from:
- https://drive.google.com/drive/folders/15dMx0VoWLJVF7TPu7daEmCV62_0T6jIm?usp=sharing


For Stable Diffusion 1.5, download:
- https://huggingface.co/runwayml/stable-diffusion-v1-5/tree/main
- Required file: v1-5-pruned.ckpt

Expected structure:

```text
/pretrains
  /models
    config.yaml
    v1-5-pruned.ckpt
  /generation
    checkpoint.pth
  

/datasets
  /imagenet_images
  eeg_splits_all.pth
  eeg_splits_single.pth
  eeg_signals_std_5_95.pth

/code
  /eeg_core
    mae_for_eeg.py
    trainer.py
    utils.py
  /diffusion_core
    eeg_diffusion_model.py
    utils.py
    /models
      ... (from LDM)
    /modules
      ... (from LDM)
  pretrain_eeg_encoder.py
  train_eeg_diffusion.py
  generate_eeg_images.py
  data_loader.py
  image_metrics.py
  config.py
```

## Environment Setup
Create and activate the conda environment from env.yaml:

```sh
conda env create -f env.yaml
conda activate daproj
```

## Generate Images With Trained Checkpoints
Example command:

```sh
python code/generate_eeg_images.py --dataset EEG --model_path pretrains/generation/checkpoint.pth --splits_path datasets/eeg_splits_single.pth --eeg_signals_path datasets/eeg_signals_std_5_95.pth --config_patch pretrains/models/config15.yaml
```

![results](assets/results.png)

## Acknowledgement
This repository builds on publicly available code from:
- Mind-vis: https://github.com/zjc062/mind-vis
- Stable Diffusion: https://github.com/CompVis/stable-diffusion


