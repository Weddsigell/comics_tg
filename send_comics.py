import json
from pathlib import Path
import requests


def publish_comics_tg(token: str, id_channel: str, img: Path, text: str=''):
    img = {
        "photo": open(img, "rb")
    }
    media = [
        {
            'type': 'photo',
            'media': 'attach://photo',
            'caption': text
        }
    ]
    
    response = requests.post(
        f'https://api.telegram.org/bot{token}/sendMediaGroup',
        data={
            'media': json.dumps(media),
            'chat_id': id_channel,
        },
        files=img
    )
    response.raise_for_status()
