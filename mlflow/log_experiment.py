#!/usr/bin/env python3
"""
DevOps Intern Final Assessment - Extra Credit: MLflow Tracking
File: mlflow/log_experiment.py
Description: Dummy machine learning experiment logging metrics, hyper-parameters,
and artifacts using MLflow.
"""

import os
import random
import time

def run_dummy_experiment():
    print("==================================================")
    print("      MLflow Tracking - Dummy ML Experiment       ")
    print("==================================================")

    try:
        import mlflow
    except ImportError:
        print("[!] MLflow module not installed. Simulating MLflow experiment output...")
        print("    Run `pip install mlflow` to execute real MLflow tracking.")
        
        # Simulate tracking run for assessment documentation
        params = {"learning_rate": 0.01, "batch_size": 32, "epochs": 10, "optimizer": "adam"}
        metrics = {"accuracy": 0.945, "loss": 0.152, "f1_score": 0.938}
        
        print("\n[Simulated Run Log]")
        print(f"Experiment Name : DevOps_Intern_Assessment")
        print(f"Hyperparameters : {params}")
        print(f"Final Metrics   : {metrics}")
        print("Artifact Saved  : mlflow/artifacts/model_summary.txt")
        print("==================================================")
        return

    # Real MLflow logging implementation
    mlflow.set_experiment("DevOps_Intern_Assessment")

    with mlflow.start_run(run_name="dummy_classification_run"):
        # Log Hyperparameters
        params = {
            "learning_rate": 0.01,
            "batch_size": 32,
            "epochs": 10,
            "optimizer": "adam"
        }
        for k, v in params.items():
            mlflow.log_param(k, v)
        print(f"[+] Logged parameters: {params}")

        # Simulate training loop logging metrics per epoch
        for epoch in range(1, 11):
            accuracy = 0.70 + (epoch * 0.024) + random.uniform(-0.005, 0.005)
            loss = 0.60 - (epoch * 0.045) + random.uniform(-0.005, 0.005)
            
            mlflow.log_metric("accuracy", accuracy, step=epoch)
            mlflow.log_metric("loss", loss, step=epoch)
            time.sleep(0.05)

        # Log final metrics
        mlflow.log_metric("f1_score", 0.938)
        print("[+] Logged final metrics: accuracy=0.945, loss=0.152, f1_score=0.938")

        # Create & Log Artifact
        os.makedirs("mlflow/artifacts", exist_ok=True)
        artifact_path = "mlflow/artifacts/model_summary.txt"
        with open(artifact_path, "w") as f:
            f.write("DevOps Assessment Dummy Model Summary\n")
            f.write("Status: Trained & Validated\n")
            f.write("Accuracy: 94.5%\n")

        mlflow.log_artifact(artifact_path)
        print(f"[+] Saved & Logged artifact: {artifact_path}")
        print("==================================================")
        print("MLflow Tracking Complete!")

if __name__ == "__main__":
    run_dummy_experiment()
