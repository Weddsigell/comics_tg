import random
from environs import Env
from download_comics import get_comic, download_img
from send_comic import publish_comic_tg
import argparse


LAST_COMICS_NUM = 3143


def create_parser(default_token: str, default_channel: str):
    parser = argparse.ArgumentParser(
        description=(
            'Публикует случайный комикс в группу телеграмм. '
            'Для работы нужен телеграмм бот и он должен быть '
            'администратором канала в который публикуются комиксы.'
        )
    )
    parser.add_argument(
        '--token_tg_bot',
        help=(
            'Токен телеграмм бота. По умолчанию берется из env файла'
        ),
        default=default_token
    )
    parser.add_argument(
        '--id_tg_channel',
        help=(
            'Id канала в телеграмм. Например(@ChannelName). '
            'По умолчанию берется из env файла'
        ),
        default=default_channel
    )

    return parser.parse_args()


def main():
    env = Env()
    env.read_env()
    args = create_parser(env.str('TOKEN_TG_BOT'), env.str('ID_TG_CHANNEL'))
    token_tg_bot = args.token_tg_bot
    id_tg_channel = args.id_tg_channel

    num_comics = random.randint(1, LAST_COMICS_NUM)
    comic_url = f'https://xkcd.com/{num_comics}/info.0.json'
    comic = get_comic(comic_url)
    img = download_img(comic['img'])
    try:
        publish_comic_tg(token_tg_bot, id_tg_channel, img, comic['alt'])
    except Exception as e:
        raise e
    finally:
        img.unlink()
    

if __name__ == "__main__":
    main()
