# 05 · Deep learning on satellite images (EuroSAT)

**Goal:** train, evaluate and explain a convolutional neural network (CNN) that classifies Sentinel-2 image patches into 10 land-cover classes (annual crop, pasture, forest, river, …), using PyTorch.

Dataset: EuroSAT RGB, 27,000 labelled 64×64 Sentinel-2 patches (Helber et al., 2019). `torchvision` downloads it automatically (~90 MB).

## Run

```bash
pip install torch torchvision scikit-learn matplotlib
cd 05-deep-learning-eurosat
python train.py --smoke                 # 1-minute check with random data, no download
python train.py --epochs 5              # real training on CPU (~20–40 min)
```

Free GPU option: open the script in **Google Colab** (Runtime → Change runtime type → GPU) for a 10× speed-up.

## Milestones

| # | Do | Learn |
|---|---|---|
| 1 | Run `--smoke`, then read every line of `train.py` and comment what it does | tensors, `Dataset`, `DataLoader`, training loop |
| 2 | Train `SmallCNN` for 5 epochs; record test accuracy in `RESULTS.md` | train/validation/test split, overfitting |
| 3 | Plot the confusion matrix (`--plot`); which classes are confused, and why? | evaluation beyond accuracy |
| 4 | Add data augmentation (random flips/rotations) and compare | regularisation |
| 5 | Swap in a pretrained `resnet18` (transfer learning) and compare | fine-tuning |
| 6 | Use the **13-band** EuroSAT MS version instead of RGB: change the first layer's input channels | multispectral input — this is where remote sensing beats normal photos |
| 7 | Write half a page: how would you adapt this to your UAV field images or to SOC mapping? What is spatial cross-validation and why does random splitting overstate accuracy for maps? | research judgement |

## Done when

`RESULTS.md` has a table comparing SmallCNN, +augmentation, ResNet18 and the multispectral model, plus the confusion-matrix figure.
