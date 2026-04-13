# Week 07 - Friday Assignment (NLP Evaluation & Production)

## Overview
This project evaluates sentiment models for ShopSense and provides a production recommendation.

## Contents
- Class imbalance analysis
- Model evaluation (F1, precision, recall)
- Constraint testing (latency, multilingual, generalization)
- Cost model
- Production recommendation + monitoring

## Requirements
```
pip install pandas numpy scikit-learn nltk
```

## Run
```
cd week07/friday/notebooks
jupyter notebook
```

Open `assignment.ipynb`

## Notes
- Uses F1-score instead of accuracy due to imbalance
- Includes cost-based decision making
