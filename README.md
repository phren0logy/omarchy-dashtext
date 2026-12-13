# Dashtext for the Omarchy bar

Capture a thought without leaving your current window. Drop text or a web link on the Inbox count to save it immediately, or open the chevron to resume an unfinished capture.

![Dashtext menu with pinned and recent drafts](preview.png)

## Install

This widget uses Omarchy’s Quickshell bar and plugin manager. You’ll need Git, Python 3 at `/usr/bin/python3`, and [Dashtext for Omarchy](https://github.com/phren0logy/dashtext) **0.6.0 or later** on Quickshell’s PATH. The plugin installs only the widget. No background service is required.

Download the Arch package and verify its checksum against the [app release](https://github.com/phren0logy/dashtext/releases). For example, to install version 0.6.0 on x86_64, run these commands from the download directory.

```sh
sudo pacman -U ./dashtext-omarchy-0.6.0-1-x86_64.pkg.tar.zst
dashtext --version
dashtext list --widget-state
```

The widget limits each read to two seconds and accepts up to 128 bytes for the count and 16 KiB each for titles and clipboard history. Closing the menu cancels in-flight reads of titles and clipboard previews.

Search and clipboard history use the app’s Python 3 helpers. Search uses Omarchy’s menu with Walker as a fallback. Failed drops use `notify-send` from libnotify.

**Already have a Dashtext widget?** All editions share the ID `phren0logy.dashtext`. Save local edits and note your bar placement before switching.

- For a widget installed by `dashtext omarchy widget install`, run `dashtext omarchy widget remove`.
- For one installed from a release bundle, run `omarchy plugin remove phren0logy.dashtext`.

Review the plugin code before installing. Omarchy plugins run with your user permissions. To install from Git and enable it, run

```sh
omarchy plugin add https://github.com/phren0logy/omarchy-dashtext.git --enable
```

If the menu asks you to install Dashtext, verify the commands above, then choose **Check again**. If you changed PATH after login, start a new desktop session so Quickshell inherits it.

## Capture and open drafts

| Gesture | Action |
| --- | --- |
| Click the count | Open Inbox |
| Right-click | Start or resume Quick Capture. A dot marks unfinished text. |
| Middle-click | Search drafts |
| Drop text or web links | Save directly to Inbox |
| Click the chevron | Open Quick Capture, Scratchpad, Today’s Note, Search, clipboard history, or a pinned or recent draft |

Move with the arrow keys, J/K or Tab. Press Enter or Space to choose an item and Esc to close. The menu shows up to three pinned drafts and five recent drafts. Trash stays hidden.

Choose **Capture from clipboard history…** to see up to ten recent text previews. Selecting one saves the text to Inbox and leaves your clipboard untouched. If history changes, reopen the picker to refresh it. Images and entries marked sensitive are excluded. Other clips can still contain private information.

## Privacy and settings

The widget fetches titles only while the menu is open and requests clipboard previews only when you open history. Closing the menu clears both lists. For screen sharing, hide titles and clipboard history with the first command below. Opening Search still shares titles and tags with the local launcher, where they may appear in process arguments.

```sh
omarchy bar set phren0logy.dashtext showTitles false --json
omarchy bar set phren0logy.dashtext autoRefresh false --json
omarchy bar set phren0logy.dashtext confirmSaves false --json
```

The second command stops the 30-second fallback check. Local save events still update the count and contain no draft text. The third hides save confirmations. Use `true` to restore any default.

## Update or remove

This repository checks published Dashtext packages (including betas) daily. It imports a widget only when its version increases and the archive matches GitHub’s SHA-256 digest.

Update the widget with `omarchy plugin update phren0logy.dashtext`. Update the app separately through its package or installation method.

Remove the widget with `omarchy plugin remove phren0logy.dashtext`. Your app, drafts and shortcuts remain in place.

## Credits and license

[Dashtext for Omarchy](https://github.com/phren0logy/dashtext) builds on [Dashtext by Josh Thomas](https://github.com/joshuadavidthomas/dashtext). Thanks to Josh for the original native editor, Quick Capture and local draft library.

[Drafts by Agile Tortoise](https://getdrafts.com/) inspired this workflow. If you use Apple devices, please download Drafts and consider buying a [Drafts Pro subscription](https://docs.getdrafts.com/draftspro) to support its creators.

This plugin and its documentation were prepared with AI assistance from Codex. Licensed under [Apache 2.0](LICENSE).
