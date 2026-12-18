# Machine Learning Project Workflow

**Book:** Hands-On Machine Learning with Scikit-Learn and PyTorch\
**Chapter:** 2 --- End-to-End Machine Learning Project

> Living notes: add concise, useful points as you progress through the
> chapter. Keep details focused on the purpose, decisions, and outputs
> of each step.

## Typical ML Project Workflow

1.  [ ] Frame the problem
2.  [ ] Get the data
3.  [ ] Explore and visualize the data
4.  [ ] Prepare the data for machine learning algorithms
5.  [ ] Select a model and train it
6.  [ ] Fine-tune the model
7.  [ ] Present the solution
8.  [ ] Launch, monitor, and maintain the system

------------------------------------------------------------------------

## 1. Frame the Problem

### Goal

Understand the **business objective** before building a model.

### Questions to ask

-   **What is the business objective?** How will the company use the
    model's output?
-   **What does the current solution look like?** Is there an existing
    process or model to use as a baseline?

### Why this matters

The business objective determines: - How to frame the ML problem. -
Which algorithms to consider. - Which performance metric to use. - How
much effort to spend tuning the model.

### Example: District Housing Price Prediction

-   **Prediction:** A district's median housing price.
-   **Business use:** Help decide whether investing in a district is
    worthwhile.
-   **Downstream use:** The prediction is passed to another ML system
    along with other signals; that system performs investment analysis.
-   **Implication:** Prediction accuracy is important because it can
    influence investment decisions.

### Existing process (from the text provided)

-   Experts manually collect up-to-date district information.
-   When the actual median housing price is unavailable, they estimate
    it using complex rules.
-   This process is costly and time-consuming.
-   Estimates can be inaccurate (the text gives examples of errors
    greater than 30%).

### Data opportunity

-   Census data contains median housing prices for thousands of
    districts, along with other district information.
-   This makes it a potentially useful dataset for training a model to
    predict a district's median housing price.

### Key takeaway

**Start with the business problem, not the algorithm.** Understand how
the prediction will be used and what the current solution can serve as a
baseline.

### Select a Performance Measure

**Goal:** Choose a metric to evaluate how accurately the model makes predictions.

#### Common Regression Metrics

**1. RMSE (Root Mean Squared Error)**
- Measures the typical prediction error.
- Squares errors, giving higher weight to larger errors.
- More sensitive to outliers.
- Preferred when large prediction errors are particularly undesirable.

**2. MAE (Mean Absolute Error)**
- Measures the average absolute prediction error.
- Treats all errors proportionally.
- Less sensitive to outliers compared to RMSE.
- Useful when the dataset contains many outliers.

**Key Difference:**
- RMSE penalizes large errors more heavily.
- MAE treats errors more uniformly.
- Lower values indicate better predictions for both metrics.

**Note:** The choice of performance metric depends on the dataset and business objective.

For detailed formula explanations and examples, refer to `ml_metrics_and_formulas.md`.

------------------------------------------------------------------------

## 2. Get the Data

*Add concise notes here as you read.*

## 3. Explore and Visualize the Data

*Add concise notes here as you read.*

## 4. Prepare the Data

*Add concise notes here as you read.*

## 5. Select and Train a Model

*Add concise notes here as you read.*

## 6. Fine-Tune the Model

*Add concise notes here as you read.*

## 7. Present the Solution

*Add concise notes here as you read.*

## 8. Launch, Monitor, and Maintain

*Add concise notes here as you read.*

------------------------------------------------------------------------

## Quick Project Review

Use this at the end of the chapter to check your understanding:

-   [ ] Can I explain the business objective?
-   [ ] Can I describe where the model's output will be used?
-   [ ] Can I explain why the chosen metric fits the objective?
-   [ ] Can I describe the data, preparation, training, and evaluation
    process?
-   [ ] Can I explain how the model will be deployed and monitored?
