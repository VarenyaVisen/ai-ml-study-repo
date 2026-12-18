# Machine Learning Metrics & Formula Explanations

**Reference:** Hands-On Machine Learning with Scikit-Learn and PyTorch

This document contains important ML mathematical notations, formulas,
definitions, and simple examples.

---

# 1. Common Machine Learning Notations

These notations are commonly used throughout machine learning.

| Notation | Meaning |
|---|---|
| `m` | Number of instances in the dataset |
| `x(i)` | Feature vector of the i-th instance |
| `y(i)` | Actual label / target value of the i-th instance |
| `X` | Matrix containing feature values of all instances |
| `h` | Prediction function (hypothesis) |
| `h(x(i))` | Model's predicted value for the i-th instance |
| `ŷ(i)` | Predicted value, also called y-hat |
| `y` | Vector containing actual target values |

### Understanding the Notations

**1. Instance (m)**

An instance represents one data sample.

Example:
If a dataset contains 2,000 districts:

`m = 2000`

**2. Feature Vector (x(i))**

Contains all feature values of one instance, excluding its label.

Example: First district:

- Longitude = -118.29
- Latitude = 33.91
- Population = 1,416
- Median income = 38,372

**3. Label (y(i))**

The actual value we want the model to predict.

Example:

`y(1) = 156400`

**4. Feature Matrix (X)**

Contains feature vectors of all instances.

- One row represents one instance.
- One column represents one feature.
- Labels are excluded.

**5. Hypothesis (h)**

The model's prediction function.

Example:

`h(x(1)) = 158400`

This means the model predicts a median housing price of $158,400.

**6. Prediction Error**

Difference between predicted and actual values.

`Prediction Error = ŷ(i) - y(i)`

Example:

`158400 - 156400 = 2000`

The model overestimated the housing price by $2,000.

---

# 2. RMSE (Root Mean Squared Error)

### Definition

RMSE measures the typical difference between predicted values and actual values.

It squares the errors before averaging them and takes the square root of the result.

### Formula

$$
RMSE(X,y,h) =
\sqrt{\frac{1}{m}\sum_{i=1}^{m}(h(x^{(i)})-y^{(i)})^2}
$$

### Formula Breakdown

1. Calculate the difference between predicted and actual values.
2. Square each error.
3. Calculate the average of all squared errors.
4. Take the square root.

### Easy Example

Suppose a model predicts housing prices for 3 districts.

| District | Actual Price | Predicted Price | Error |
|---|---:|---:|---:|
| A | 100,000 | 110,000 | 10,000 |
| B | 200,000 | 190,000 | -10,000 |
| C | 300,000 | 310,000 | 10,000 |

**Step 1: Square the errors**

- A: 10,000² = 100,000,000
- B: (-10,000)² = 100,000,000
- C: 10,000² = 100,000,000

**Step 2: Calculate the mean**

$$
MSE = \frac{100M+100M+100M}{3}
$$

$$
MSE = 100,000,000
$$

**Step 3: Take the square root**

$$
RMSE = \sqrt{100,000,000}
$$

$$
\boxed{RMSE = 10,000}
$$

### Interpretation

The model's RMSE is $10,000.

A lower RMSE generally indicates better predictions.

### When to Use RMSE

- When large prediction errors are particularly undesirable.
- When outliers are relatively rare.
- When you want to penalize larger errors more heavily.

### Important Characteristics

- Sensitive to outliers.
- Larger errors have a disproportionately greater impact.
- Expressed in the same unit as the target variable.

---

# 3. MAE (Mean Absolute Error)

### Definition

MAE measures the average absolute difference between predicted values and actual values.

Unlike RMSE, it does not square the errors.

### Formula

$$
MAE(X,y,h) =
\frac{1}{m}\sum_{i=1}^{m}|h(x^{(i)})-y^{(i)}|
$$

### Formula Breakdown

1. Calculate the difference between predicted and actual values.
2. Take the absolute value of each error.
3. Calculate the average of all absolute errors.

### Easy Example

Using the same predictions:

| District | Actual Price | Predicted Price | Absolute Error |
|---|---:|---:|---:|
| A | 100,000 | 110,000 | 10,000 |
| B | 200,000 | 190,000 | 10,000 |
| C | 300,000 | 310,000 | 10,000 |

**Step 1: Take absolute errors**

- A: |10,000| = 10,000
- B: |-10,000| = 10,000
- C: |10,000| = 10,000

**Step 2: Calculate the average**

$$
MAE = \frac{10000+10000+10000}{3}
$$

$$
\boxed{MAE = 10,000}
$$

### Interpretation

The average absolute prediction error is $10,000.

### When to Use MAE

- When the dataset contains many outliers.
- When you don't want large errors to receive disproportionately higher penalties.
- When you want an easily interpretable average prediction error.

### Important Characteristics

- Less sensitive to outliers than RMSE.
- Treats errors proportionally.
- Expressed in the same unit as the target variable.

---

# 4. RMSE vs MAE

| Comparison | RMSE | MAE |
|---|---|---|
| Full Form | Root Mean Squared Error | Mean Absolute Error |
| Operation | Squares errors | Takes absolute errors |
| Outlier Sensitivity | High | Lower |
| Large Error Penalty | Higher | Proportional |
| Best Used When | Large errors are costly | Outliers should have less influence |

### Important Concept: Outliers

An outlier is a data point that is unusually far from other observations.

Example:

Suppose prediction errors are:

`10, 10, 10, 10, 100`

**MAE:**

$$
MAE = \frac{10+10+10+10+100}{5} = 28
$$

**RMSE:**

$$
RMSE = \sqrt{\frac{10^2+10^2+10^2+10^2+100^2}{5}}
$$

$$
RMSE \approx 45.17
$$

Notice how RMSE is considerably higher because of the large error (100).

This demonstrates why RMSE is more sensitive to outliers than MAE.

---

# 5. Distance Metrics (Norms)

RMSE and MAE can be understood as different ways of measuring the distance between:

- Vector of predicted values.
- Vector of actual target values.

### L2 Norm (Euclidean Norm)

- Associated with RMSE.
- Uses squared differences and a square root.
- Gives greater importance to larger errors.
- Represents the familiar straight-line distance.

### L1 Norm (Manhattan Norm)

- Associated with MAE.
- Uses the sum of absolute differences.
- Less sensitive to large errors.
- Similar to travelling along city blocks instead of taking a straight-line path.

### General Lk Norm

$$
\|v\|_k =
\left(\sum_{i=1}^{n}|v_i|^k\right)^{1/k}
$$

Where:
- `v` = vector containing values.
- `n` = number of elements.
- `k` = norm index.

Important special cases:

- L0: Counts the number of non-zero elements.
- L1: Sum of absolute values.
- L2: Euclidean distance.
- L∞: Maximum absolute value.

**Key Concept:**

The higher the norm index, the more it focuses on larger values and neglects smaller ones.

This is why RMSE is more sensitive to outliers than MAE.

---

# Quick Revision

- RMSE = Square errors → Average → Square root.
- MAE = Absolute errors → Average.
- RMSE is more sensitive to outliers.
- MAE is less sensitive to outliers.
- Both are regression evaluation metrics.
- Lower RMSE or MAE indicates better predictions.
- The choice depends on the business objective and dataset.