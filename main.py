import random
from environs import Env
from download_comics import get_comics, download_img
from send_comics import publish_comics_tg
env = Env()
env.read_env()


TOKEN_TG_BOT = env.str('TOKEN_TG_BOT')
ID_TG_CHANNEL = env.str('ID_TG_CHANNEL')


def main():
    num_comics = random.randint(1, 3143)
    comics_url = f'https://xkcd.com/{num_comics}/info.0.json'
    comics = get_comics(comics_url)
    img = download_img(comics['img'], comics['title'])
    publish_comics_tg(TOKEN_TG_BOT, ID_TG_CHANNEL, img, comics['alt'])
    img.unlink()


if __name__ == "__main__":
    main()
