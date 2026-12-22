# PGV attenuation experiments

Compare random forest and neural-network predictions with the attenuation plots from the original study.

## Start here

| Goal | Entry point |
| --- | --- |
| Explore historical results without data | [Rendered plots](view/README.md) |
| Revisit the original models | [Random forest](0RandomForest.ipynb) · [Neural network](0neural%20network.ipynb) |
| Compare event curves | [Attenuation figures](attenuation%20graph.ipynb) |
| Run a trained predictor | [Companion XGBoost app](https://github.com/chiba1sonny/PGV-Prediction-Streamlit-demo) |

## Reproduce a small experiment

```sh
python -m pip install -r requirements.txt
python -m unittest -v
python benchmark.py example.csv
```

The included **synthetic** CSV exercises the pipeline. Its scores have no scientific meaning. Replace it with a CSV containing event_id, Mw, Distance, Depth and logpgv. Use consistent units and record your log convention. The benchmark holds out one entire earthquake at a time and reports mean absolute error in log units for each event. A scaled MLP and a random forest use the same folds. Scaling is fitted inside each training fold.

## Original notebooks

Run `jupyter lab` from this directory. The historical CSVs are absent. The training notebooks read the first three columns of `1.csv` as features and the fourth as target. Plot cells also read scenario and event files such as `D8M5.csv` and `kumamoto.csv`. The new benchmark uses named columns and a separate evaluation design. Its scores are not directly comparable with the original random row split.

---

## What is PGV attenuation
- The attenuation relationship is a method to predict the ground motion intensity(peak ground velocity) of earthquake that may occur in the future based on the ground motion records of past earthquakes.
- The attenuation refers to the phenomenon that the farther away from the epicenter, the weaker the earthquake intensity. The previous attenuation relationships are empirical equations that predict the level of ground shaking, based on the source characteristics (e.g., earthquake magnitude), the propagation path (e.g., the shortest distance from the fault), and the local site conditions, etc.
- As the development of statistical analysis methods and more ground motion records are obtained, the research of attenuation relationship has been greatly developed. Futhermore, due to the lack of ground motion records near the epicenter, it was found that previous attenuation relationships have low reliability at close range. Therefore, it is useful to develop new attenuation relationships of peak ground velocity (PGV) using machine learning methods.

## Intro
- This project tries to develop new attenuation relationships of peak ground velocity using machine learning methods: random forest, neural network, support vector machine, and XGBoost. In order to compare with the predictors obtained by machine learning, we have also constructed a new attenuation relationship of peak ground velocity using three-stage regression procedure(the emprical attenuation eauqtion).

## Data
- 6,944 ground motion records at 1,184 seismic observation stations which were observed during the 32 earthquakes from 1997 to 2011 in Japan are employed to construct the attenuation relationships. Ground motion records from the 4 recent earthquakes are used as the test set. 

## Variables
- The objective variable---PGV
- The explanatory variables---Mw,r,H,Si (Si is dummy variable)

## Construction of attenuation equation
$$log⁡PGV=-1.541+0.648Mw-0.00153r-log⁡(⁡r+0.0033*10**(0.5Mw))+0.00299H+Ci$$
- Ci is the station correction factor.
- It is derived from three stage regression model proposed by Molas and Yamazaki using our own data.
- Below is the comparison with other attenuation equations.

![image](https://user-images.githubusercontent.com/68838083/122856360-9fb23480-d351-11eb-9d60-27cca906cc14.png)

## Construction of machine learning models
- Here show the predicted attenuation curves for PGV obtained by the regression analysis, random forest, and neural network for the magnitudes of 5.0, 6.0 and 7.0 earthquakes with depth of 5 km.

![image](https://user-images.githubusercontent.com/68838083/122856433-c3757a80-d351-11eb-9d6c-4c869c1ee882.png)

![image](https://user-images.githubusercontent.com/68838083/122856445-c7a19800-d351-11eb-948c-ad01d5d1e5b0.png)

![image](https://user-images.githubusercontent.com/68838083/122856461-cd977900-d351-11eb-8352-b810c332e591.png)

## Result of test set
- Observations (Obs) and predictions (Pre) of the 4 recent earthquakes by predictors of the the attenuation equation (AE), random forest (RF), neural network (NN). Red points represent the prediction by the attenuation equation; blue points represent the prediction by the random forest predictor; orange points represent the prediction by the neural network predictor; and green points represent the observed data, respectively.

![test](https://user-images.githubusercontent.com/68838083/200756570-4b26cb58-34bc-4471-bed8-9a240d9e80c4.PNG)
