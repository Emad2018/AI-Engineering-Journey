# MLOps: Extra Reading

Short summaries of topics outside the core curriculum. No notebooks are planned for them.

## MLOps Fundamentals

- **Introduction to MLOps**: Engineering practice for running models reliably.
- **Reproducibility and Configuration**: Version code, data, settings and environment.
- **MLOps Maturity Levels**: From manual steps to automated pipelines.

## Experiment Tracking

- **Experiment Tracking Fundamentals**: Record what produced each result.
- **Tracking Parameters Metrics and Artifacts**: What to log for every run.
- **Experiment Tracking Tool Comparison**: MLflow is self-hosted and open; others add hosted features.

## Model Registry

- **Model Registry Fundamentals**: A catalogue of versioned models.
- **Model Versioning and Promotion**: Move models through staging to production.

## ML Pipelines

- **Pipeline Fundamentals**: Repeatable, dependent steps.
- **Airflow**: Schedules workflows defined in Python.
- **Kubeflow Pipelines**: Machine learning pipelines on Kubernetes.
- **Feature Stores**: Share features consistently between training and serving.

## Data Versioning

- **Data Versioning Fundamentals**: Reproduce the exact data behind a model.
- **Data Validation**: Check schema and ranges before training.

## Model Deployment

- **Batch vs Online Inference**: Score on a schedule or on request.
- **Canary Blue Green and Shadow**: Release gradually and keep rollback easy.
- **Edge Deployment**: Run on the device under memory and latency limits.

## Model Serving

- **Model Serving Fundamentals**: Expose predictions through a service.
- **Model Packaging and ONNX**: A portable format across runtimes.
- **Serving Frameworks Comparison**: Choose by model type, throughput and operational cost.

## Model Monitoring

- **Prometheus and Grafana**: Collect metrics and chart them.
- **Logging and Alerting**: Structured logs and actionable alerts.

## Model Drift

- **Data Drift**: The input distribution changes.
- **Concept Drift**: The relation between inputs and target changes.
- **Retraining Strategies**: Retrain on a schedule or on a trigger.

## Docker

- **Docker Compose**: Run several containers together.

## Kubernetes

- **Kubernetes Fundamentals**: Orchestrates containers across machines.
- **Deployments and Services**: Manage replicas and give them a stable address.
- **Scaling and GPU Workloads**: Autoscaling and GPU scheduling.

## CI CD for ML

- **CI CD Fundamentals**: Test and release automatically.
- **Testing Data and Models**: Check data, behaviour and performance thresholds.
- **Continuous Training**: Retrain automatically with quality gates.

## Cloud ML

- **Cloud ML Overview**: Managed training, hosting and pipelines.
- **Azure Machine Learning**: Microsoft's managed ML platform.
- **Google Vertex AI**: Google Cloud's managed ML platform.
- **Cloud Platform Comparison**: Follow your data, team skills and cost.

## MLflow

- **MLflow Projects and Models**: Standard packaging for code and models.

## FastAPI

- **FastAPI Fundamentals**: Typed Python web APIs with generated documentation.
- **Request Validation with Pydantic**: Reject bad input at the boundary.
- **Testing and Securing APIs**: Test endpoints; add authentication and limits.

[Back to MLOps](README.md)
