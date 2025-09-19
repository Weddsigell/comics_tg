import mimetypes
import os
from pathlib import Path
from urllib.parse import urlparse
import requests


def get_comics(comics_url: str) -> dict:
    response = requests.get(comics_url)
    response.raise_for_status()
    
    return response.json()


def download_img(img_url: str, path_file: Path=Path.cwd()) -> Path:
    response = requests.get(img_url)
    response.raise_for_status()

    path_file = path_file / f'temp_file'
    with open(path_file, 'wb') as file:
        file.write(response.content)
    
    return path_file
