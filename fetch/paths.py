"""Stub for the image build: fetch_assets.py only needs ASSETS (env ENGINE_ASSETS)."""
import os
from pathlib import Path
ASSETS = Path(os.environ.get('ENGINE_ASSETS', '/opt/rc/assets'))
