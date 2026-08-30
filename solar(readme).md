&#x20;                   **RAW DATA**

&#x20;                      **│**

&#x20;                      **▼**

&#x20;            **Remove unnecessary columns**

&#x20;                      **│**

&#x20;                      **▼**

&#x20;            **Date feature engineering**

&#x20;                      **│**

&#x20;                      **▼**

&#x20;               **Define X and y**

&#x20;                      **│**

&#x20;                      **▼**

&#x20;             **Train / Test Split**

&#x20;                      **│**

&#x20;            **┌─────────┴─────────┐**

&#x20;            **▼                   ▼**

&#x20;     **COMPLETE LINEAR       COMPLETE TREE**

&#x20;        **PIPELINE              PIPELINE**

&#x20;            **│                   │**

&#x20;            **▼                   ▼**

&#x20;        **Imputation           Imputation**

&#x20;            **│                   │**

&#x20;            **▼                   ▼**

&#x20;     **Frequency Encoding   Frequency Encoding**

&#x20;            **│                   │**

&#x20;            **▼                   ▼**

&#x20;      **Target Encoding      Target Encoding**

&#x20;            **│                   │**

&#x20;            **▼                   ▼**

&#x20;      **One-Hot Encoding     One-Hot Encoding**

&#x20;            **│                   │**

&#x20;            **▼                   ▼**

&#x20;         **Scaling               │**

&#x20;            **│                   │**

&#x20;            **▼                   ▼**

&#x20;      **Linear Models         Tree Models**

&#x20;            **│                   │**

&#x20;            **└─────────┬─────────┘**

&#x20;                      **▼**

&#x20;               **Compare 8 Models**

&#x20;                      **│**

&#x20;                      **▼**

&#x20;                **Best Model**

&#x20;                      **│**

&#x20;                      **▼**

&#x20;             **Hyperparameter Tuning**

&#x20;                      **│**

&#x20;                      **▼**

&#x20;                **Old vs Tuned**

&#x20;                      **│**

&#x20;                      **▼**

&#x20;             **Feature Importance**

&#x20;                      **│**

&#x20;                      **▼**

&#x20;                   **SHAP**

&#x20;                      **│**

&#x20;                      **▼**

&#x20;             **solar\_best\_model.pkl**

