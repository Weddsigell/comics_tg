import random
from environs import Env
from download_comic import get_comic, download_img
from send_comic import publish_comic_tg


LAST_COMIC_NUM = 3143


def main():
    env = Env()
    env.read_env()
    token_tg_bot = env.str('TOKEN_TG_BOT')
    id_tg_channel = env.str('ID_TG_CHANNEL')

    num_comic = random.randint(1, LAST_COMIC_NUM)
    comic_url = f'https://xkcd.com/{num_comic}/info.0.json'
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
