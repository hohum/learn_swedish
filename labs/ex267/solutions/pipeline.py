"""Day 4. The bun forecast as a pipeline: prepare data, train, record a metric, and announce the result.

Run: python pipeline.py     Output: pipeline.yaml, which you import in OpenShift AI
"""
from pathlib import Path

from kfp import compiler, dsl

IMAGE = "registry.access.redhat.com/ubi9/python-312:latest"


@dsl.component(base_image=IMAGE, packages_to_install=["scikit-learn==1.7.2"])
def prepare(workspace: str, rows: int) -> str:
    """Write the data to the shared workspace, so that the next step need not download it."""
    import os
    import numpy as np
    rng = np.random.default_rng(1)
    people = rng.normal(40, 6, rows)
    path = os.path.join(workspace, "buns.csv")
    np.savetxt(path, np.column_stack([people, people * 0.8 + rng.normal(0, 2, rows)]), delimiter=",")
    return path


@dsl.component(base_image=IMAGE, packages_to_install=["scikit-learn==1.7.2"])
def train(workspace: str, path: str, model: dsl.Output[dsl.Model], metrics: dsl.Output[dsl.Metrics]) -> float:
    import joblib
    import numpy as np
    from sklearn.linear_model import LinearRegression
    from sklearn.metrics import mean_absolute_error
    data = np.loadtxt(path, delimiter=",")
    half = len(data) // 2
    fitted = LinearRegression().fit(data[:half, :1], data[:half, 1])
    joblib.dump(fitted, model.path)
    error = float(mean_absolute_error(data[half:, 1], fitted.predict(data[half:, :1])))
    # >>> Record `error` in the metrics artifact under the name "mean_error", so that runs can be compared.
    metrics.log_metric("mean_error", error)
    # <<<
    return error


# >>> Write a container component `announce(error: float)` with @dsl.container_component. It returns a
# >>> dsl.ContainerSpec that uses the image registry.access.redhat.com/ubi9/ubi-minimal:latest and echoes the error.
@dsl.container_component
def announce(error: float):
    return dsl.ContainerSpec(
        image="registry.access.redhat.com/ubi9/ubi-minimal:latest",
        command=["echo"], args=["Mean error in buns:", error])
# <<<


@dsl.pipeline(
    name="bun-forecast",
    pipeline_config=dsl.PipelineConfig(workspace=dsl.WorkspaceConfig(size="1Gi")),
)
def bun_forecast(rows: int = 500):
    prepared = prepare(workspace=dsl.WORKSPACE_PATH_PLACEHOLDER, rows=rows)
    trained = train(workspace=dsl.WORKSPACE_PATH_PLACEHOLDER, path=prepared.output)
    # >>> Limit the training step to 1 CPU and 1 GiB of memory (set_cpu_limit, set_memory_limit).
    trained.set_cpu_limit("1").set_memory_limit("1Gi")
    # <<<
    # >>> Run `announce` with the error from training. Training has several outputs: use trained.outputs["Output"].
    announce(error=trained.outputs["Output"])
    # <<<


def compile_pipeline() -> Path:
    target = Path(__file__).resolve().parent / "pipeline.yaml"
    # >>> Compile bun_forecast to `target` with compiler.Compiler().compile.
    compiler.Compiler().compile(bun_forecast, str(target))
    # <<<
    return target


if __name__ == "__main__":
    print("Wrote", compile_pipeline())
