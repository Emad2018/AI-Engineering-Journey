"""Core curriculum: area -> {topic directory: notebook names}.

Other topics are summarised in each area's EXTRA_READING.md.
"""

PY = {
    "02_Advanced_Python": "Python_Data_Model, Concurrency_Threads_and_Processes",
    "09_Iterators_and_Generators": "Generators_and_Yield",
    "10_Decorators": "Function_Decorators",
    "11_Async_Programming": "Asyncio_Fundamentals",
    "12_Type_Hints": "Type_Hinting_Basics",
    "13_Testing": "Pytest_Fundamentals, Testing_ML_Code",
}

MATH = {
    "01_Linear_Algebra": "Scalars_Vectors_and_Matrices, Matrix_Operations, Eigenvalues_and_Eigenvectors, Matrix_Decompositions_and_SVD",
    "02_Calculus": "Partial_Derivatives_and_Gradients, Chain_Rule",
    "03_Probability": "Conditional_Probability_and_Bayes_Theorem, Continuous_Distributions, Expectation_Variance_and_Covariance",
    "04_Statistics": "Maximum_Likelihood_Estimation",
    "06_Inferential_Statistics": "Hypothesis_Testing",
    "07_Optimization": "Gradient_Descent_Mathematics",
    "09_Information_Theory": "Cross_Entropy_and_KL_Divergence",
}

DA = {
    "01_NumPy": "Broadcasting, Vectorization_and_Ufuncs",
    "02_Pandas": "Selection_and_Filtering, GroupBy_and_Aggregation, Merging_Joining_and_Reshaping",
    "03_Data_Cleaning": "Missing_Values",
    "04_Exploratory_Data_Analysis": "EDA_Workflow",
    "07_Data_Preprocessing": "Preprocessing_Pipelines",
    "08_SQL_for_Data_Analysis": "Joins, Window_Functions",
}

ML = {
    "01_ML_Fundamentals": "Train_Validation_Test_Splits, Bias_Variance_Tradeoff, Scikit_Learn_API_and_Pipelines, Data_Leakage",
    "02_Supervised_Learning": "",
    "02_Supervised_Learning/01_Regression": "Linear_Regression, Ridge_Regression",
    "02_Supervised_Learning/02_Classification": "Logistic_Regression, Decision_Tree_Classification, Random_Forest_Classification, XGBoost_Classification",
    "02_Supervised_Learning/04_Model_Selection": "Cross_Validation",
    "02_Supervised_Learning/05_Hyperparameter_Tuning": "Optuna",
    "03_Unsupervised_Learning": "",
    "03_Unsupervised_Learning/01_Clustering": "K_Means, DBSCAN, Clustering_Evaluation_and_Comparison",
    "03_Unsupervised_Learning/02_Dimensionality_Reduction": "PCA",
    "03_Unsupervised_Learning/03_Anomaly_Detection": "Statistical_Anomaly_Detection, Isolation_Forest",
    "07_Model_Evaluation": "Regression_Metrics, Classification_Metrics, ROC_and_Precision_Recall_Curves",
    "09_Imbalanced_Learning": "Imbalanced_Data_Fundamentals",
    "10_Time_Series_Machine_Learning": "Time_Series_Validation, Supervised_Forecasting_with_Lag_Features",
    "11_Explainable_AI": "SHAP",
}

DL = {
    "01_Deep_Learning_Fundamentals": "Activation_Functions, Loss_Functions, Training_Loop_and_Hyperparameters",
    "02_Neural_Networks": "Multilayer_Perceptron, Neural_Network_from_Scratch",
    "03_Backpropagation": "Backpropagation_Algorithm, Vanishing_and_Exploding_Gradients",
    "04_Optimization_Algorithms": "Adam_and_AdamW",
    "05_Regularization": "Dropout, Batch_and_Layer_Normalization",
    "06_Convolutional_Neural_Networks": "Convolution_and_Pooling, Transfer_Learning",
    "08_LSTM_GRU": "LSTM",
    "09_Transformers": "Transformer_Architecture",
    "10_Attention_Mechanisms": "Scaled_Dot_Product_Attention, Multi_Head_Attention",
    "16_PyTorch": "Autograd, Datasets_and_DataLoaders, PyTorch_Training_Pipeline",
}

GENAI = {
    "02_LLM_Fundamentals": "How_LLMs_Work, Decoding_and_Sampling, Context_Windows, LLM_Model_Comparison",
    "03_Tokenization": "Tokenization_Basics",
    "04_Prompt_Engineering": "Prompting_Fundamentals, Structured_Outputs",
    "05_Embeddings": "Embedding_Fundamentals",
    "06_Vector_Databases": "Approximate_Nearest_Neighbor_Indexes",
    "07_RAG": "Document_Loading_and_Chunking, Building_a_RAG_Pipeline",
    "08_Advanced_RAG": "Hybrid_Search, Reranking, RAG_Evaluation",
    "09_Fine_Tuning": "Fine_Tuning_Fundamentals",
    "10_PEFT_LoRA_QLoRA": "LoRA",
    "11_LLM_Evaluation": "Evaluation_Fundamentals",
    "12_LLM_Security": "Prompt_Injection",
}

AGENTS = {
    "01_Agent_Fundamentals": "Agent_Loop",
    "02_Agent_Architectures": "ReAct",
    "03_Tool_Calling": "Tool_Calling_Fundamentals, Model_Context_Protocol",
    "05_Agent_Memory": "Memory_Retrieval_and_Summarization",
    "10_LangGraph": "LangGraph_Fundamentals",
    "12_Agent_Evaluation": "Agent_Evaluation_Fundamentals, Tracing_and_Observability",
    "13_Agent_Security": "Agent_Threat_Model",
}

MLOPS = {
    "01_MLOps_Fundamentals": "ML_Lifecycle",
    "05_Data_Versioning": "DVC",
    "06_Model_Deployment": "Deployment_Strategies",
    "08_Model_Monitoring": "Monitoring_Fundamentals",
    "09_Model_Drift": "Drift_Detection_Methods",
    "10_Docker": "Docker_Fundamentals, Dockerfiles_for_ML",
    "12_CI_CD_for_ML": "GitHub_Actions_for_ML",
    "13_Cloud_ML": "AWS_SageMaker",
    "14_MLflow": "MLflow_Tracking, MLflow_Model_Registry",
    "15_FastAPI": "Serving_Models_with_FastAPI",
}

# folder, display title, topics, cheat sheet folder, extra cheat sheet, prerequisites
AREAS = [
    ("01_Python", "Python Programming", PY, "15_Cheat_Sheets", "06_Built_Ins_and_Complexity", "General programming experience"),
    ("02_Mathematics", "Mathematics for AI/ML", MATH, "11_Cheat_Sheets", "06_Notation_Reference", "School algebra and basic Python"),
    ("03_Data_Analysis", "Data Analysis", DA, "11_Cheat_Sheets", "06_SQL_Reference", "Python fundamentals and basic statistics"),
    ("04_Machine_Learning", "Classical Machine Learning", ML, "12_Cheat_Sheets", "06_Algorithm_Selection", "Python, NumPy, Pandas, linear algebra, calculus and probability"),
    ("05_Deep_Learning", "Deep Learning", DL, "18_Cheat_Sheets", "06_PyTorch_Reference", "Machine learning fundamentals, linear algebra and calculus"),
    ("06_Generative_AI", "Generative AI and LLMs", GENAI, "17_Cheat_Sheets", "06_Prompt_Patterns", "Deep learning fundamentals and Transformers"),
    ("07_AI_Agents", "AI Agents", AGENTS, "14_Cheat_Sheets", "06_Agent_Design_Patterns", "LLM fundamentals, prompting and RAG"),
    ("08_MLOps", "MLOps", MLOPS, "16_Cheat_Sheets", "06_Docker_and_Kubernetes_Commands", "Machine learning workflow, Git and the command line"),
]
