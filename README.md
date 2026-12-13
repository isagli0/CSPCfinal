# CSPC - Computer Science for Physics and Chemistry, Final Project

## Setup
Create the environment:
conda env create -f environment.yml
conda activate cspcfinal

**What we built:**
- a conda environment with all libraries' versions specified, for reproducibility; and a clean reposirory structure.
- reliable `pytest` checks, which ensure that everything is in place and works as intended
- a program to clean garbage data in the uci air quality dataset
- a program for scientific study of the dataset which generates new data

**Discussion on what this study is about and how it was implemented**
air quality is essential for multiple reasons. bad air quality is not only harmful for health, but can also mess up some equipment. so, being aware about air quallity in an environment is universally a good thing. 

this study includes: a quick look to what happens with concentrations of *CO (carbon monoxide), NMHC (non-methane hydrocarbons), and NOx (nitrogen oxides)*; do concentrations of those same substances *correlate* with their sensor readings, and if they do, what is the "rule" for them (how the sensors can be *calibrated*).

to make this study real, multiple methods were used. 
first of all, we needed to clean data from undefined values (denoted as -200 in the original dataset) and for this *pandas* library was used. it allows to extract .csv file to a dataframe and make alterations to it (in this case, remove unneeded data), and save clean data in a new .csv file.
after that the clean data is acquired to work with, we can look at the concentrations of mentioned substances, and we notice that safe limit is exceeded for almost every one of them. so in area this data was recorded in, watching air quality is especially important. and so it is in many other areas. 
then, we take a look at correlations between real concentrations and sensor readings for corresponding substances, so using *matplotlib* library we scatter this data. the first two data, especially the first one, showed strong positive correlation, although not necessarily linear. the other data showed a strange, but still strong non-linear negative correlation.
after that we are sure that there definitely are strong correlations, we can calculate how strong they are using pearson and spearman methond from *scipy.stats* library and export this data to *stats_tests.csv*.
then, to define a "rule" to calibrate the sensors we use machine learning via *scikit-learn* library. polynomials of different degrees (1-5) are derived and checked for fitting. the results are plotted and the data including r^2, rmse etc. are plotted too and exported to fit_summary.csv. 

**Conclusion**
a big enough dataset analysis can tell a lot about whatever is needed to study. in this case, air quality was studied. the correlations were successfully found and measured, calibration rules were derived using machine learning with all data acquired being cleanly visualised and saved

