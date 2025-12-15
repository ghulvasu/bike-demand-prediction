import yaml
from pathlib import Path
from pydantic import BaseModel
from pydantic_settings import BaseSettings, SettingsConfigDict

# Define the Project Structure relative to this file
# This points to the root of your project
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# 1. Pydantic Models for YAML validation
class DataConfig(BaseModel):
    raw_file_path: str
    processed_dir: str

class ModelConfig(BaseModel):
    target_col: str
    test_size: float
    random_state: int
    experiment_name: str

class ProjectConfig(BaseModel):
    name: str
    version: str
    description: str

# 2. Main Config Class combining YAML + Environment Variables
class Settings(BaseSettings):
    # Load from .env
    APP_ENV: str = "development"
    MLFLOW_TRACKING_URI: str
    REDIS_URL: str
    
    # Sub-configs from YAML
    project: ProjectConfig
    data: DataConfig
    model: ModelConfig

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    @classmethod
    def load_config(cls) -> "Settings":
        """Load YAML config and merge with Env variables"""
        yaml_path = PROJECT_ROOT / "config" / "config.yaml"
        
        with open(yaml_path, "r") as f:
            yaml_data = yaml.safe_load(f)
        
        # We pass the YAML data as kwargs to the Settings class
        # Pydantic will validate types automatically
        return cls(**yaml_data)

# Singleton instance to be imported elsewhere
settings = Settings.load_config()

if __name__ == "__main__":
    # Quick test to verify it works
    print(f"Loaded config for project: {settings.project.name}")
    print(f"Tracking URI: {settings.MLFLOW_TRACKING_URI}")