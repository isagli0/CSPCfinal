import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
from scipy.optimize import minimize
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
from sklearn.preprocessing import PolynomialFeatures
from sklearn.pipeline import make_pipeline
from pathlib import Path

df=pd.read_csv('data/processed/air_quality_clean.csv')
print("data loaded successfully")
Path("results").mkdir(parents=True, exist_ok=True)

#lets find out what is happening with concentrations of given gases over time
fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(15, 5))
ax1.scatter(df["CO(GT)"],df["t"], color='blue', alpha=0.5) #should not be more than 10000 µg/m3 according to WHO guidelines
ax2.scatter(df["NMHC(GT)"],df["t"], color='red', alpha=0.5) #should not be more than 160 µg/m3 according to WHO guidelines
ax3.scatter(df["NOx(GT)"],df["t"], color='green', alpha=0.5) #10 µg/m3 according to WHO guidelines
ax1.set_xlabel("CO(GT) (µg/m3)")
ax1.set_ylabel("Time (hours)")
ax2.set_xlabel("NMHC(GT) (µg/m3)")
ax2.set_ylabel("Time (hours)")
ax3.set_xlabel("NOx(GT) (µg/m3)")
ax3.set_ylabel("Time (hours)")
plt.tight_layout()
plt.savefig("results/fig_concentrations.png")
plt.close(fig)

#is there a correlation between the sensor readings and the actual gas concentrations? lets scatter the data and find out
fig1, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(15, 5))
ax1.scatter(df["PT08.S1(CO)"],df["CO(GT)"], color='blue', alpha=0.5)
ax2.scatter(df["PT08.S2(NMHC)"],df["NMHC(GT)"], color='red', alpha=0.5)
ax3.scatter(df["PT08.S3(NOx)"],df["NOx(GT)"], color='green', alpha=0.5)
ax1.set_xlabel("PT08.S1(CO) (sensor reading)")
ax1.set_ylabel("CO(GT) (µg/m3)")
ax2.set_xlabel("PT08.S2(NMHC) (sensor reading)")
ax2.set_ylabel("NMHC(GT) (µg/m3)")
ax3.set_xlabel("PT08.S3(NOx) (sensor reading)")
ax3.set_ylabel("NOx(GT) (µg/m3)")
plt.tight_layout()
plt.savefig("results/fig_series.png")


#correlation is visible, lets dig deeper
tests=[["PT08.S1(CO)","CO(GT)"],
["PT08.S2(NMHC)","NMHC(GT)"],
["PT08.S3(NOx)","NOx(GT)"]]

statistics={}
fits={}

fig, [[ax1,ax2,ax3,ax4,ax5],[ax6,ax7,ax8,ax9,ax10],[ax11,ax12,ax13,ax14,ax15]] = plt.subplots(nrows=3, ncols=5, figsize=(35, 21))
bf=[[ax1,ax2,ax3,ax4,ax5],[ax6,ax7,ax8,ax9,ax10],[ax11,ax12,ax13,ax14,ax15]]
for i in range(len(tests)):
    print(f"***{tests[i][0]} vs {tests[i][1]}***")
    temp=df[[tests[i][0],tests[i][1]]].dropna()

    r,p=stats.pearsonr(temp[tests[i][0]],temp[tests[i][1]])
    print(f"Pearson correlation coefficient: {r}")
    print(f"p_r: {p}")
    rho,p_rho=stats.spearmanr(temp[tests[i][0]],temp[tests[i][1]])
    print(f"Spearman correlation coefficient: {rho}")
    print(f"p_rho: {p_rho}")
    if p<0.001:
        p="<0.001"
    if p_rho<0.001:
        p_rho="<0.001"

    statistics[f"{tests[i][0]} vs {tests[i][1]}"] = {
        "r": r,
        "p": p,
        "rho": rho,
        "p_rho": p_rho,
    }

    

    for deg in [1, 2, 3, 4, 5]:
        print(f"Polynomial degree: {deg}")       
        X=temp[[tests[i][0]]]
        y=temp[tests[i][1]]
        X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42)
        model = make_pipeline(PolynomialFeatures(degree=deg),
        LinearRegression())
        model.fit(X_train, y_train)
        y_pred=model.predict(X_test)
        mse=mean_squared_error(y_test, y_pred)
        rmse = np.sqrt(mse)
        mae = mean_absolute_error(y_test, y_pred)
        r2=r2_score(y_test, y_pred)
        print(f"MSE: {mse}")
        print(f"RMSE: {rmse}")
        print(f"MAE: {mae}")
        print(f"R^2: {r2}\n")

        #lets check our model for fit by putting the graph of predicted values on the graph of actual values
        bf[i][deg-1].scatter(X_test, y_test, color='blue', alpha=0.5, label='Actual values')
        bf[i][deg-1].scatter(X_test, y_pred, color='red', alpha=0.5, label='Predicted values')
        bf[i][deg-1].set_xlabel(tests[i][0])
        bf[i][deg-1].set_ylabel(tests[i][1])
        bf[i][deg-1].set_title(f"{tests[i][0]} vs {tests[i][1]} with polynomial degree {deg}")
        bf[i][deg-1].legend()

        fits[f"{tests[i][0]} vs {tests[i][1]} with polynomial degree {deg}"] = {
            "test": f"{tests[i][0]} vs {tests[i][1]}",
            "degree": deg,
            "mse": mse,
            "rmse": rmse,
            "mae": mae,
            "r2": r2
        }
plt.savefig("results/fig_fit.png")

#lets see how the accuracy of the model changes with polynomial degree
fig2, ([ax1, ax2], [ax3, ax4]) = plt.subplots(nrows=2, ncols=2, figsize=(10, 10))
for i in range(len(tests)):
    degrees = [1, 2, 3, 4, 5]
    mse_values = [fits[f"{tests[i][0]} vs {tests[i][1]} with polynomial degree {deg}"]["mse"] for deg in degrees]
    rmse_values = [fits[f"{tests[i][0]} vs {tests[i][1]} with polynomial degree {deg}"]["rmse"] for deg in degrees]
    mae_values = [fits[f"{tests[i][0]} vs {tests[i][1]} with polynomial degree {deg}"]["mae"] for deg in degrees]
    r2_values = [fits[f"{tests[i][0]} vs {tests[i][1]} with polynomial degree {deg}"]["r2"] for deg in degrees]

    line_color = 'blue' if i == 0 else ('red' if i == 1 else 'green')
    ax1.plot(degrees, mse_values, marker='o', color=line_color, label=f"{tests[i][0]} vs {tests[i][1]}")
    ax2.plot(degrees, rmse_values, marker='o', color=line_color, label=f"{tests[i][0]} vs {tests[i][1]}")
    ax3.plot(degrees, mae_values, marker='o', color=line_color, label=f"{tests[i][0]} vs {tests[i][1]}")
    ax4.plot(degrees, r2_values, marker='o', color=line_color, label=f"{tests[i][0]} vs {tests[i][1]}")
ax1.set_xlabel("Polynomial Degree")
ax1.set_ylabel("MSE")
ax1.set_title("MSE vs Polynomial Degree")
ax2.set_xlabel("Polynomial Degree")
ax2.set_ylabel("RMSE")
ax2.set_title("RMSE vs Polynomial Degree")
ax3.set_xlabel("Polynomial Degree")
ax3.set_ylabel("MAE")
ax3.set_title("MAE vs Polynomial Degree")
ax4.set_xlabel("Polynomial Degree")
ax4.set_ylabel("R^2")
ax4.set_title("R^2 vs Polynomial Degree")
ax1.legend()
ax2.legend()
ax3.legend()
ax4.legend()
plt.tight_layout()
plt.savefig("results/fig_errors.png")


statistics_df = pd.DataFrame.from_dict(statistics, orient='index')
fits_df = pd.DataFrame.from_dict(fits, orient='index')
statistics_df.to_csv("results/stats_tests.csv", index=False)
fits_df.to_csv("results/fit_summary.csv", index=False)

