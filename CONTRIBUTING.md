# Contributing

This is for adding or changing icons in this repository. To use the icons in Home Assistant, see the [README](README.md#installation).

## The svg
Put it in the `StarTrek` folder.

- Name it in lower case letters, digits and hyphens, such as `borg-drone.svg`. The file name is the icon name.
- Use filled paths only. Convert strokes, text and other shapes to paths, and leave out styles.
- Leave out colors, so the icon follows the Home Assistant theme.
- Fill a square `viewBox`, such as `0 0 24 24`.
- Put the creator and license in the metadata, as in the other svgs. The build stops without them.

## Credits
If the icon is not your own, check that its license allows sharing it, and add it to `CREDITS.md` and `NOTICE`.

## Rebuild
Add a new icon to one of the groups in `gallery/build.py`. Then rebuild the icon pack and the gallery, and commit the results:

```sh
uv run pack/build.py
python3 gallery/build.py
```

The first command needs [uv](https://docs.astral.sh/uv/). `icons.gif`, at the top of the README, is not rebuilt by these commands.

## The site
The [documentation site](https://adejong5.github.io/star-trek-icons/) is built from the icon pack, the groups in `gallery/build.py`, `CREDITS.md` and `README.md`. GitHub rebuilds it on each push to `main`, so there is nothing to commit. To see it on your computer:

```sh
python3 site/build.py
python3 -m http.server -d _site
```

The names and the list of icons too detailed for Spook are at the top of `site/build.py`. The glow colors are in `gallery/build.py`, because the README gallery uses them too.

## Releases
People who installed from the Marketplace get the change once it is on the `main` branch. If a GitHub release is ever published, they get new releases instead.
