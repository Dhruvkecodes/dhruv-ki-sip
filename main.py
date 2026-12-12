from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

from fastapi import FastAPI

api_path = Path(__file__).with_name("import requests.py")
api_spec = spec_from_file_location("quest_api", api_path)
if api_spec is None or api_spec.loader is None:
    raise ImportError(f"Unable to load quest API from {api_path}")

api_module = module_from_spec(api_spec)
api_spec.loader.exec_module(api_module)
app: FastAPI = api_module.app