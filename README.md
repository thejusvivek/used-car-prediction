# 🚗 Used Car Price Prediction

An interactive machine learning web application built with **Python**, **Scikit-learn**, and **Streamlit** that estimates the resale value of a used car (in ₹ Lakhs) based on key vehicle and ownership attributes.

---

## ✨ Features
- **Instant Price Estimation:** Predicts used car selling prices in ₹ Lakhs using a trained regression model (`model (1).pkl`).
- **Interactive Input Controls:** Allows users to configure showroom price, kilometers driven, vehicle age, previous owners, fuel type, seller type, and transmission.
- **Clean Streamlit UI:** Includes a project overview sidebar and structured form inputs for quick testing.

---

## 🛠️ Tech Stack
- **Language:** Python
- **Web Framework:** Streamlit
- **Machine Learning:** Scikit-learn
- **Data Processing:** Pandas, NumPy

---

## 📊 Input Features
The model evaluates the following vehicle parameters to generate predictions:
- **Present Price (`Present_Price`):** Current ex-showroom price of the vehicle (in ₹ Lakhs)
- **Kilometers Driven (`Kms_Driven`):** Total distance the car has been driven
- **Car Age (`Car_Age`):** Age of the vehicle in years
- **Previous Owners (`Owner`):** Number of prior owners (`0`, `1`, or `3`)
- **Fuel Type:** `Petrol`, `Diesel`, or `CNG`
- **Seller Type:** `Dealer` or `Individual`
- **Transmission:** `Manual` or `Automatic`
-
