import os
import sys
import logging
import subprocess
import traceback

# Configure logging for tracking pipeline health and data validation metrics
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[logging.StreamHandler(sys.stdout)]
)
logger = logging.getLogger("OptimizePipeline")


def validate_environment():
    """Validates that necessary directories and dependencies exist."""
    logger.info("Validating local environment and paths...")

    current_dir = os.getcwd()
    logger.info(f"Current Working Directory: {current_dir}")

    target_path = os.path.join(current_dir, "src", "dataset", "preprocess", "scene_graphs.py")
    if os.path.exists(target_path):
        logger.info(f"Found required module: {target_path}")
        return True
    else:
        logger.warning(f"Warning: 'scene_graphs.py' not found at expected path: {target_path}")
        return False


def run_preprocessing_module(module_name):
    """Executes a specific preprocessing module via python -m syntax."""
    logger.info(f"Triggering preprocessing pipeline for: {module_name}")
    try:
        # Runs python -m src.dataset.preprocess.<module_name> safely within the current environment
        cmd = [sys.executable, "-m", f"src.dataset.preprocess.{module_name}"]
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)

        logger.info(f"Successfully processed {module_name}.")
        if result.stdout:
            logger.info(f"Output: {result.stdout.strip()}")

    except subprocess.CalledProcessError as e:
        logger.error(f"Preprocessing failed for {module_name} with exit code {e.returncode}")
        logger.error(f"Stderr: {e.stderr.strip()}")
        raise
    except Exception as e:
        logger.error(f"Unexpected error executing {module_name}: {str(e)}")
        logger.error(traceback.format_exc())
        raise


def run_optimization_pipeline():
    """Main entry point to execute the optimization and preprocessing sequence."""
    logger.info("=== Starting G-Retriever Pipeline Optimization ===")

    has_valid_env = validate_environment()

    if has_valid_env:
        # Run preprocessing for scene graphs as outlined in the framework setup
        run_preprocessing_module("scene_graphs")
    else:
        logger.warning("Skipping preprocessing execution due to missing target modules.")

    logger.info("=== Pipeline Optimization Routine Finished Successfully ===")


if __name__ == "__main__":
    try:
        run_optimization_pipeline()
    except Exception as ex:
        logger.critical(f"Critical pipeline failure: {ex}")
        sys.exit(1)