import mimetypes
import os
from pathlib import Path
from urllib.parse import urlparse
import requests


def get_comics(comics_url: str) -> dict:
    response = requests.get(comics_url)
    response.raise_for_status()
    
    return response.json()


def _get_image_ext(response: requests.Response) -> str | None:
    content_type = response.headers.get("Content-Type", "").split(";")[0]
    if content_type.startswith("image/"):
        ext = mimetypes.guess_extension(content_type)
        if ext: return ext
    
    path = urlparse(response.url).path
    ext = os.path.splitext(path)[1].lower()
    if ext: return ext

    return None


def download_img(img_url: str, img_name: str, path_file: Path=Path.cwd() / 'images') -> Path | None:
    response = requests.get(img_url)
    response.raise_for_status()

    ext = _get_image_ext(response)
    if not ext: return None
    path_file = path_file / f'{img_name}{ext}'
    dirname = os.path.split(path_file)[0]
    Path(dirname).mkdir(parents=True, exist_ok=True)
    with open(path_file, 'wb') as file:
        file.write(response.content)
    
    return path_file
