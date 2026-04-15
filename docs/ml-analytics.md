# Analytics and ML Pipeline

## Purpose

The analytics and ML layer turns operational placement data into insights and predictions. It supports both descriptive analytics for dashboards and predictive analytics for student outcomes.

## Two Analytics Modes

### Descriptive Analytics

Focus:
- What happened
- What is happening now
- Which department or company is performing better

Examples:
- Placement percentage
- Average package by department
- Company hiring counts
- Year-over-year growth

### Predictive Analytics

Focus:
- What is likely to happen
- Which students are at risk
- What salary range is expected
- Which skills need improvement

Examples:
- Placement probability
- Salary prediction
- Job recommendation
- Skill-gap analysis

## Data Sources for ML

Training data can come from:

- Student academic records
- Skills and certifications
- Project and internship history
- Aptitude or assessment scores
- Historical applications and placement outcomes
- Company or job characteristics

## Placement Prediction Model

### Goal

Predict the likelihood that a student will get placed.

### Target Variable

- Binary output such as placed vs not placed

### Input Features

- CGPA
- 10th marks
- 12th marks
- Backlogs
- Department
- Programming skills
- Framework exposure
- Soft skill scores
- Project count and complexity
- Internship experience
- Certification count
- Aptitude score

### Candidate Algorithms

- Logistic Regression for baseline
- Random Forest for non-linear patterns and feature importance
- Gradient Boosting or XGBoost for improved predictive power
- Neural Networks only if dataset scale justifies added complexity

### Recommended Progression

1. Start with Logistic Regression for interpretability.
2. Compare with Random Forest and Gradient Boosting.
3. Choose the best model using validation metrics and explainability tradeoffs.

## Salary Prediction Model

### Goal

Estimate a likely salary band for a student.

### Input Features

- Student employability features
- Department
- Internship profile
- Company tier
- Role type
- Location if available

### Algorithms

- Linear Regression for baseline
- Random Forest Regressor for non-linear relationships

### Output

- Minimum predicted salary
- Median expected salary
- Maximum predicted salary

## Recommendation and Matching Engine

### Purpose

Suggest jobs, companies, or preparation actions to students.

### Possible Approaches

- Content-based filtering using skills, CGPA, role fit, and eligibility
- Collaborative filtering using historical patterns
- Hybrid model that blends both

### Example Recommendation Outputs

- Best-fit job roles
- Missing skills for target company
- High-probability application opportunities

## Skill-Gap Analysis

Skill-gap analysis compares:

- Current student profile
- Required skills for target role or company

Outputs:

- Missing skills
- Low-proficiency skills
- Recommended learning actions

## ML Pipeline Stages

### 1. Data Collection

- Pull historical placement and profile data from MySQL
- Merge across students, skills, applications, and placement results

### 2. Data Cleaning

- Handle missing values
- Remove or cap outliers
- Normalize inconsistent skill names
- Resolve invalid numeric ranges

### 3. Feature Engineering

- Encode department and categorical variables
- Transform skills into machine-readable indicators
- Aggregate project, internship, and certification counts
- Create placement-readiness scores if useful

### 4. Dataset Split

- Training set
- Validation set
- Test set

### 5. Model Training

- Train baseline first
- Compare advanced models
- Store performance metrics

### 6. Evaluation

Classification metrics:

- Accuracy
- Precision
- Recall
- F1 score
- ROC-AUC

Regression metrics:

- MAE
- RMSE
- R-squared

### 7. Model Persistence

- Save model artifact with `joblib` or `pickle`
- Version each trained model

### 8. Serving

- Load model in backend ML service
- Transform input request to feature vector
- Generate inference
- Return prediction plus explanation metadata

### 9. Monitoring

- Log prediction requests and outcomes
- Track model version used
- Periodically compare predicted vs actual results

## Explainability

Explainability matters because users should understand why a prediction was produced.

Possible methods:

- Logistic Regression coefficients
- Random Forest feature importance
- SHAP values for richer explanations

Display ideas:

- Top factors helping placement chances
- Top factors reducing placement chances
- Skill suggestions based on importance

## Analytics API Backing Strategy

Dashboards should avoid expensive live computations on every request. Recommended approach:

- Use optimized SQL queries for simple stats
- Cache expensive aggregations in Redis
- Refresh some dashboard tiles on schedule

## Interview Talking Points

- Start simple with interpretable ML, then improve complexity only if accuracy gains justify it.
- Model serving is separated from training because inference is an online workflow and training is an offline workflow.
- Prediction logging is important for auditability, debugging, and future retraining.
