# Star Trek Icons
A set of icon svgs from Star Trek. Some of these are hand drawn. Others are sourced and scaled from [The Noun Project](https://thenounproject.com) and [Game-icons.net](https://game-icons.net). All attributions are included in the xml inside each svg.  

![Slideshow of icons and their names, in white on a starfield with a colored glow](icons.gif)

See every icon, search them and copy their names on the [Star Trek Icons site](https://adejong5.github.io/star-trek-icons/).

# Installation
There are three ways to add the icons to Home Assistant. The icon names are the same in each, only the part in front differs:

| Method | What to type | Best for |
| --- | --- | --- |
| [Marketplace](#marketplace) | `star-trek:borg-drone` | Most people. Home Assistant tells you about updates. |
| [Custom Icons](#custom-icons) | `local:StarTrek/borg-drone` | You already use Custom Icons, or want to edit the svgs. |
| [Spook](#spook) | `my:borg-drone` | You already use Spook, or only want a few icons. |

The names are in the [gallery](#gallery), and all three methods add the icons to the icon picker.

## Marketplace
The Marketplace is part of Home Assistant 2026.11 and newer.

[![Open your Home Assistant instance and open this repository in the Marketplace.](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=adejong5&repository=star-trek-icons&category=plugin)

1. Use the button above, or go to **Settings > Marketplace**, select **Add from link** and enter `adejong5/star-trek-icons`. Home Assistant asks you to connect a GitHub account the first time you add a link.
2. Open **Star Trek Icons** in the list and select **Install**.
3. Add this to `configuration.yaml`, so the icons also show outside dashboards, such as in the sidebar and in Settings:

   ```yaml
   frontend:
     extra_module_url:
       - /local/community/star-trek-icons/star-trek-icons.js
   ```

   If you already have a `frontend:` section, add the lines to that one.
4. Restart Home Assistant and refresh your browser.

On Home Assistant 2026.10 or older, add the repository to [HACS](https://www.hacs.xyz/docs/faq/custom_repositories/) as a custom repository of the type Dashboard. The other steps are the same.

## Custom Icons
1. Install the [Custom Icons integration](https://github.com/thomasloven/hass-custom_icons#installation).
2. Copy the `StarTrek` folder from this repository to the `<config>/custom_icons` folder created by the integration.
3. Press the **Reload** button on the Custom Icons integration's settings page, and make sure the "Local" set is enabled.
4. Refresh your browser, discarding the cache (F12 > Network > Disable Cache > F5).

To update, copy the folder again and repeat steps 3 and 4.

## Spook
Spook 6 can [add icons from svg files](https://spook.boo/icons).

1. Install [Spook](https://spook.boo/installation).
2. Download the icons you want from the [StarTrek folder](StarTrek).
3. Drop them on the **Icons** page of Spook's panel, up to 20 at a time, and save each one.

`delta-flyer`, `federation-full`, `human-face` and `romulan-warbird` are too detailed for Spook, which allows 16 KB for an icon. Use another method for those.

# Gallery
Put the start for your installation method in front of the name, such as `star-trek:` or `local:StarTrek/`. The icons have no color of their own, so in Home Assistant they follow your theme and entity colors.

<!-- gallery:start -->
### Starfleet and the Federation

<table>
<tr>
<td align="center" valign="top" width="420"><img src="gallery/starfleet-badge.svg" width="96" height="96" alt="starfleet-badge"><br><code>starfleet-badge</code></td>
<td align="center" valign="top" width="420"><img src="gallery/starfleet-badge-outline.svg" width="96" height="96" alt="starfleet-badge-outline"><br><code>starfleet-badge-outline</code></td>
</tr>
<tr>
<td align="center" valign="top" width="420"><img src="gallery/starfleet-delta.svg" width="96" height="96" alt="starfleet-delta"><br><code>starfleet-delta</code></td>
<td align="center" valign="top" width="420"><img src="gallery/starfleet-star.svg" width="96" height="96" alt="starfleet-star"><br><code>starfleet-star</code></td>
</tr>
<tr>
<td align="center" valign="top" width="420"><img src="gallery/starfleet-star-outline.svg" width="96" height="96" alt="starfleet-star-outline"><br><code>starfleet-star-outline</code></td>
<td align="center" valign="top" width="420"><img src="gallery/starfleet-command-star.svg" width="96" height="96" alt="starfleet-command-star"><br><code>starfleet-command-star</code></td>
</tr>
<tr>
<td align="center" valign="top" width="420"><img src="gallery/starfleet-star-badge.svg" width="96" height="96" alt="starfleet-star-badge"><br><code>starfleet-star-badge</code></td>
<td align="center" valign="top" width="420"><img src="gallery/starfleet-star-badge-outline.svg" width="96" height="96" alt="starfleet-star-badge-outline"><br><code>starfleet-star-badge-outline</code></td>
</tr>
<tr>
<td align="center" valign="top" width="420"><img src="gallery/federation-full.svg" width="96" height="96" alt="federation-full"><br><code>federation-full</code></td>
<td align="center" valign="top" width="420"><img src="gallery/federation-sparse.svg" width="96" height="96" alt="federation-sparse"><br><code>federation-sparse</code></td>
</tr>
<tr>
<td align="center" valign="top" width="420"><img src="gallery/daystrom-institute.svg" width="96" height="96" alt="daystrom-institute"><br><code>daystrom-institute</code></td>
</tr>
</table>

### Ships and stations

<table>
<tr>
<td align="center" valign="top" width="420"><img src="gallery/uss-enterprise-nx-01-solid.svg" width="96" height="96" alt="uss-enterprise-nx-01-solid"><br><code>uss-enterprise-nx-01-solid</code></td>
<td align="center" valign="top" width="420"><img src="gallery/uss-enterprise-ncc-1701.svg" width="96" height="96" alt="uss-enterprise-ncc-1701"><br><code>uss-enterprise-ncc-1701</code></td>
</tr>
<tr>
<td align="center" valign="top" width="420"><img src="gallery/uss-enterprise-ncc-1701-solid.svg" width="96" height="96" alt="uss-enterprise-ncc-1701-solid"><br><code>uss-enterprise-ncc-1701-solid</code></td>
<td align="center" valign="top" width="420"><img src="gallery/uss-enterprise-ncc-1701-a.svg" width="96" height="96" alt="uss-enterprise-ncc-1701-a"><br><code>uss-enterprise-ncc-1701-a</code></td>
</tr>
<tr>
<td align="center" valign="top" width="420"><img src="gallery/uss-enterprise-ncc-1701-b.svg" width="96" height="96" alt="uss-enterprise-ncc-1701-b"><br><code>uss-enterprise-ncc-1701-b</code></td>
<td align="center" valign="top" width="420"><img src="gallery/uss-enterprise-ncc-1701-d.svg" width="96" height="96" alt="uss-enterprise-ncc-1701-d"><br><code>uss-enterprise-ncc-1701-d</code></td>
</tr>
<tr>
<td align="center" valign="top" width="420"><img src="gallery/uss-enterprise-ncc-1701-e.svg" width="96" height="96" alt="uss-enterprise-ncc-1701-e"><br><code>uss-enterprise-ncc-1701-e</code></td>
<td align="center" valign="top" width="420"><img src="gallery/uss-defiant-nx-74205.svg" width="96" height="96" alt="uss-defiant-nx-74205"><br><code>uss-defiant-nx-74205</code></td>
</tr>
<tr>
<td align="center" valign="top" width="420"><img src="gallery/uss-voyager-ncc-74656.svg" width="96" height="96" alt="uss-voyager-ncc-74656"><br><code>uss-voyager-ncc-74656</code></td>
<td align="center" valign="top" width="420"><img src="gallery/uss-reliant-ncc-1864.svg" width="96" height="96" alt="uss-reliant-ncc-1864"><br><code>uss-reliant-ncc-1864</code></td>
</tr>
<tr>
<td align="center" valign="top" width="420"><img src="gallery/delta-flyer.svg" width="96" height="96" alt="delta-flyer"><br><code>delta-flyer</code></td>
<td align="center" valign="top" width="420"><img src="gallery/shuttlecraft-galileo.svg" width="96" height="96" alt="shuttlecraft-galileo"><br><code>shuttlecraft-galileo</code></td>
</tr>
<tr>
<td align="center" valign="top" width="420"><img src="gallery/shuttlecraft-type-15.svg" width="96" height="96" alt="shuttlecraft-type-15"><br><code>shuttlecraft-type-15</code></td>
<td align="center" valign="top" width="420"><img src="gallery/deep-space-nine.svg" width="96" height="96" alt="deep-space-nine"><br><code>deep-space-nine</code></td>
</tr>
<tr>
<td align="center" valign="top" width="420"><img src="gallery/klingon-bird-of-prey.svg" width="96" height="96" alt="klingon-bird-of-prey"><br><code>klingon-bird-of-prey</code></td>
<td align="center" valign="top" width="420"><img src="gallery/klingon-d7.svg" width="96" height="96" alt="klingon-d7"><br><code>klingon-d7</code></td>
</tr>
<tr>
<td align="center" valign="top" width="420"><img src="gallery/romulan-warbird.svg" width="96" height="96" alt="romulan-warbird"><br><code>romulan-warbird</code></td>
<td align="center" valign="top" width="420"><img src="gallery/borg-cube.svg" width="96" height="96" alt="borg-cube"><br><code>borg-cube</code></td>
</tr>
<tr>
<td align="center" valign="top" width="420"><img src="gallery/borg-sphere.svg" width="96" height="96" alt="borg-sphere"><br><code>borg-sphere</code></td>
</tr>
</table>

### Other powers

<table>
<tr>
<td align="center" valign="top" width="420"><img src="gallery/andorian-empire.svg" width="96" height="96" alt="andorian-empire"><br><code>andorian-empire</code></td>
<td align="center" valign="top" width="420"><img src="gallery/bajor.svg" width="96" height="96" alt="bajor"><br><code>bajor</code></td>
</tr>
<tr>
<td align="center" valign="top" width="420"><img src="gallery/borg-collective.svg" width="96" height="96" alt="borg-collective"><br><code>borg-collective</code></td>
<td align="center" valign="top" width="420"><img src="gallery/cardassian-union.svg" width="96" height="96" alt="cardassian-union"><br><code>cardassian-union</code></td>
</tr>
<tr>
<td align="center" valign="top" width="420"><img src="gallery/dominion.svg" width="96" height="96" alt="dominion"><br><code>dominion</code></td>
<td align="center" valign="top" width="420"><img src="gallery/ferengi-alliance.svg" width="96" height="96" alt="ferengi-alliance"><br><code>ferengi-alliance</code></td>
</tr>
<tr>
<td align="center" valign="top" width="420"><img src="gallery/klingon-empire.svg" width="96" height="96" alt="klingon-empire"><br><code>klingon-empire</code></td>
</tr>
</table>

### Characters and species

<table>
<tr>
<td align="center" valign="top" width="420"><img src="gallery/andorian-face.svg" width="96" height="96" alt="andorian-face"><br><code>andorian-face</code></td>
<td align="center" valign="top" width="420"><img src="gallery/borg-drone.svg" width="96" height="96" alt="borg-drone"><br><code>borg-drone</code></td>
</tr>
<tr>
<td align="center" valign="top" width="420"><img src="gallery/data.svg" width="96" height="96" alt="data"><br><code>data</code></td>
<td align="center" valign="top" width="420"><img src="gallery/ferengi-face.svg" width="96" height="96" alt="ferengi-face"><br><code>ferengi-face</code></td>
</tr>
<tr>
<td align="center" valign="top" width="420"><img src="gallery/human-face.svg" width="96" height="96" alt="human-face"><br><code>human-face</code></td>
<td align="center" valign="top" width="420"><img src="gallery/klingon-face.svg" width="96" height="96" alt="klingon-face"><br><code>klingon-face</code></td>
</tr>
<tr>
<td align="center" valign="top" width="420"><img src="gallery/romulan-face.svg" width="96" height="96" alt="romulan-face"><br><code>romulan-face</code></td>
<td align="center" valign="top" width="420"><img src="gallery/trill-face.svg" width="96" height="96" alt="trill-face"><br><code>trill-face</code></td>
</tr>
<tr>
<td align="center" valign="top" width="420"><img src="gallery/vulcan-face.svg" width="96" height="96" alt="vulcan-face"><br><code>vulcan-face</code></td>
</tr>
</table>

### Gestures and gear

<table>
<tr>
<td align="center" valign="top" width="420"><img src="gallery/live-long-and-prosper-outline.svg" width="96" height="96" alt="live-long-and-prosper-outline"><br><code>live-long-and-prosper-outline</code></td>
<td align="center" valign="top" width="420"><img src="gallery/live-long-and-prosper-solid.svg" width="96" height="96" alt="live-long-and-prosper-solid"><br><code>live-long-and-prosper-solid</code></td>
</tr>
<tr>
<td align="center" valign="top" width="420"><img src="gallery/phaser.svg" width="96" height="96" alt="phaser"><br><code>phaser</code></td>
<td align="center" valign="top" width="420"><img src="gallery/klingon-bat-leth.svg" width="96" height="96" alt="klingon-bat-leth"><br><code>klingon-bat-leth</code></td>
</tr>
</table>
<!-- gallery:end -->

# Contributing
Contributions are very welcome! To add or change an icon, see [CONTRIBUTING.md](CONTRIBUTING.md).

# License
The code and packaging are licensed under [Apache 2.0](LICENSE). If you redistribute them, keep the credits in [NOTICE](NOTICE).

The icons have their own licenses. Andrew's own icons are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Icons from other creators keep their original licenses, which are listed in [CREDITS.md](CREDITS.md) and in the metadata inside each svg.

# Disclaimer
This project is a non-commercial fan production. *Star Trek* and all related marks, logos, and characters are solely owned by CBS Studios Inc. This fan production is not endorsed by, sponsored by, nor affiliated with CBS, Paramount Pictures, or any other *Star Trek* franchise.

No commercial exhibition or distribution is permitted. No alleged independent rights will be asserted against CBS or Paramount Pictures. This work is intended for personal and recreational use only.
