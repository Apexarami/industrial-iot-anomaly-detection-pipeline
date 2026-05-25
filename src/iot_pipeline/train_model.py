from src.iot_pipeline.anomaly import generate_normal_training_data, train_isolation_forest
from src.iot_pipeline.config import MODEL_PATH


def main() -> None:
    data = generate_normal_training_data()
    train_isolation_forest()
    print(f"Trained Isolation Forest on {len(data)} normal samples")
    print(f"Saved model to {MODEL_PATH}")


if __name__ == "__main__":
    main()
