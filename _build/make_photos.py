"""Crop the photos in photos.py into img/photos/ (WebP for pages, JPEG for sharing images).
Needs Pillow, and a folder of originals named <photo id>.jpg, at least 1,500px wide:

    python3 _build/make_photos.py ORIGINALS_FOLDER

Originals aren't kept in the repo; PHOTOS[...]["original"] says where each came from."""
import os
import sys

from PIL import Image, ImageOps

import photos

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'img', 'photos')


def crop(im, ratio, focus):
    fx, fy, zoom = focus
    w = min(im.width, im.height * ratio) * zoom
    h = w / ratio
    x = min(max(im.width * fx - w / 2, 0), im.width - w)
    y = min(max(im.height * fy - h / 2, 0), im.height - h)
    return im.crop((round(x), round(y), round(x + w), round(y + h)))


def main(src):
    os.makedirs(OUT, exist_ok=True)
    wanted = {(pid, 'card' if kind == 'grid' else kind) for kind, items in photos.FIGURES.values() for _, pid in items}
    wanted |= {(pid, 'og') for pid in photos.OG.values()}
    keep = set()
    for pid, shape in sorted(wanted):
        path = os.path.join(src, pid + '.jpg')
        im = ImageOps.exif_transpose(Image.open(path)).convert('RGB')
        focus = photos.PHOTOS[pid]['focus']
        if shape == 'og':
            name = f'{pid}-og.jpg'
            crop(im, 1200 / 630, focus).resize((1200, 630), Image.LANCZOS).save(os.path.join(OUT, name), quality=80, optimize=True, progressive=True)
            keep.add(name)
            continue
        ratio = photos.RATIO[shape]
        cut = crop(im, ratio, focus)
        for w in photos.CARD if shape == 'card' else photos.LEAD:
            name = f'{pid}-{shape}-{w}.webp'
            cut.resize((w, round(w / ratio)), Image.LANCZOS).save(os.path.join(OUT, name), quality=66 if w > 1000 else 74, method=6)
            keep.add(name)
    for old in set(os.listdir(OUT)) - keep:
        os.remove(os.path.join(OUT, old))
        print('removed', old)
    print(len(keep), 'files in img/photos')


if __name__ == '__main__':
    main(sys.argv[1])
