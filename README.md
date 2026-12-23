# Channel Mapparr
A Dispatcharr plugin that standardizes broadcast (OTA) and premium/cable channel names using network data and curated channel lists. It reads thirteen country databases and can also organise channels into groups, import M3U streams and create channels from streams.

> [!TIP]
> **New to Dispatcharr plugins?** Start with the **[Dispatcharr Plugin Workflow guide](https://piratesirc.github.io/Dispatcharr-Plugin-Workflow/)**.
> It explains what each plugin and tool does, where they overlap, and what order to use them in.

[![Dispatcharr plugin](https://img.shields.io/badge/Dispatcharr-plugin-8A2BE2)](https://github.com/Dispatcharr/Dispatcharr)
[![Ask DeepWiki](https://deepwiki.com/badge.svg)](https://deepwiki.com/PiratesIRC/Dispatcharr-Channel-Maparr-Plugin)
[![Workflow Guide](https://img.shields.io/badge/%F0%9F%93%96-Workflow_Guide-1F6FEB?style=flat)](https://piratesirc.github.io/Dispatcharr-Plugin-Workflow/workflow/02-channel-mapparr/)
[![Discord](https://img.shields.io/badge/Discord-Discussion-5865F2?logo=discord&logoColor=white)](https://discord.gg/Sp45V5BcxU)
[![Sponsor](https://img.shields.io/badge/Sponsor-%E2%9D%A4-EA4AAA?logo=githubsponsors&logoColor=white)](https://github.com/sponsors/PiratesIRC)
[![Hub Downloads](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fdispatcharr.github.io%2FPlugins%2Fmetadata%2Fchannel-mapparr%2Fmanifest.json&query=%24.manifest.download_count&label=Hub%20downloads)](https://github.com/Dispatcharr/Plugins/tree/main/plugins/channel-mapparr)

[![GitHub Release](https://img.shields.io/github/v/release/PiratesIRC/Dispatcharr-Channel-Maparr-Plugin?include_prereleases&logo=github)](https://github.com/PiratesIRC/Dispatcharr-Channel-Maparr-Plugin/releases)
[![Downloads](https://img.shields.io/github/downloads/PiratesIRC/Dispatcharr-Channel-Maparr-Plugin/total?color=success&label=Downloads&logo=github)](https://github.com/PiratesIRC/Dispatcharr-Channel-Maparr-Plugin/releases)

![Top Language](https://img.shields.io/github/languages/top/PiratesIRC/Dispatcharr-Channel-Maparr-Plugin)
![Repo Size](https://img.shields.io/github/repo-size/PiratesIRC/Dispatcharr-Channel-Maparr-Plugin)
![Last Commit](https://img.shields.io/github/last-commit/PiratesIRC/Dispatcharr-Channel-Maparr-Plugin)
![License](https://img.shields.io/github/license/PiratesIRC/Dispatcharr-Channel-Maparr-Plugin)

## What it does

**Naming**
* **Broadcast (OTA) station matching** for United States local affiliates, by callsign, against a bundled 6,839-station table built from the Federal Communications Commission licensing database. `ABC 5 (WEWS) CLEVELAND HD` becomes `ABC - OH Cleveland (WEWS)`. Subchannels resolve to their own network, and callsigns that are also ordinary English words are handled without false positives.
* **Customizable name format** using `{NETWORK}`, `{STATE}`, `{CITY}` and `{CALLSIGN}`.
* **Curated channel databases** for 13 countries: AU, BR, CA, DE, ES, FR, IN, MX, NL, NO, PL, UK, US.
* **Suffix for unmatched channels**, so what did not match is easy to find later.

**Matching**
* **A four-stage pipeline**: a 200-entry alias map, then exact, then substring, then fuzzy token matching. The alias stage resolves common variants such as `FNC` to `Fox News Channel` without any scoring.
* **Four sensitivity presets**, from Relaxed to Exact.
* **False-positive guards** that stop `BBC One` matching `BBC Two`, `ESPN 1` matching `ESPN 2`, and `ABC News` matching `BBC News`.
* **Provider-junk normalization**: stylized Unicode, emoji used as letters, resolution markers, bouquet tags and country prefixes are all removed before matching. Plain ASCII names are left untouched.
* **Non-Latin script support**: Cyrillic, CJK and Arabic names are preserved rather than reduced to nothing.
* **Fast**: token-based pre-filtering matches 19,000 streams against 31,000 channels in seconds.

**Organizing**
* **Category-based grouping**: move channels into groups by content category.
* **M3U stream import**: create channels from streams, organized by category, in the background.
* **Scoping**: pick the channel groups to process, or the groups to exclude, from lists of the groups that exist; each list also offers one prefix pattern per group-name prefix, such as `US|*`. An entry matching nothing refuses the run rather than silently processing everything.
* **Logos**: one default logo in bulk, or per-channel artwork fuzzy-matched against the [tv-logo/tv-logos](https://github.com/tv-logo/tv-logos) repository.

**Seeing what happened**
* **Dry Run Mode**: every mutating action writes a CSV of what it would have done, and changes nothing.
* **Show Status**: live progress and estimated time for the running or most recent operation.
* **Emailed reports**: optionally email each run as an HTML page and/or a CSV, delivered by the [Newsflasharr](https://github.com/PiratesIRC/Dispatcharr-Newsflasharr-Plugin) plugin. Off by default. **The emailed report never contains your M3U source names**, which the CSV exports do carry in their settings header, and channel names are also scrubbed of M3U account names and IP addresses. The HTML page opens as an index with its table in a collapsed section, and sorts by clicking a column heading. Newsflasharr's own Show Status action shows how many reports this plugin has built.

See the **[user guide](docs/USER-GUIDE.md)** for how to use these, and for every setting.

### The emailed report

The page opens as an index: the logo beside the title, a summary card of the run, then one section
headed **Results** carrying its row count, which starts collapsed.

![A Channel Mapparr rename preview report as it opens: the logo beside the title, a summary card listing plugin version, generation time, databases loaded, dry-run state, match sensitivity and row count, and below it a single collapsed section headed Results with a row count of 6](docs/images/emailed-report-index.png)

Click that heading and the table appears.

![The same report with the Results section expanded, showing a sortable table of channel name, proposed name, match type and score for six sample channels](docs/images/emailed-report-expanded.png)

*Sample data, shown here in dark mode; the page follows whichever theme your reader uses. Click any
column heading to sort by it; numeric columns are compared as numbers, so channel 18 sorts before 31
rather than after 102. The plugin settings that name your M3U sources are deliberately absent from
this page.*

## Requirements
* Dispatcharr v0.34.0+
* Internet access, only for **Apply Per-Channel Logos (tv-logos)**, which fetches the logo file list from GitHub. Every other action works without it. The plugin no longer checks for its own updates.
* The [Newsflasharr](https://github.com/PiratesIRC/Dispatcharr-Newsflasharr-Plugin) plugin, only if you want **emailed reports**. It is what actually sends the mail. Channel Mapparr does not require it: with Newsflasharr absent or disabled, nothing is sent and nothing fails.

## Installation
1. Log in to Dispatcharr's web UI.
2. Navigate to **Plugins**.
3. Click **Import Plugin** and upload the plugin zip file.
4. Enable the plugin after installation.

Upgrading from an earlier version has its own short procedure: see
[Updating the plugin](docs/USER-GUIDE.md#updating-the-plugin).

## No usage reporting

This plugin does not send usage counts or any other telemetry. Earlier versions reported a work total and a random install id by default; that code and its setting were removed.

## Where Channel Mapparr keeps its files

The plugin keeps its private files in its data folder. Dispatcharr creates that folder under /data/plugins/_data/, named for the plugin's slug, or its key when it has no slug. The key comes from the plugin's folder name, and the folder can carry different names on different installs (`channel-mapparr`, `channel_maparr` and `channel_mapparr` have all been seen). The folder name follows Dispatcharr's own rule (its `stable_plugin_data_path` function); this repository does not verify that rule. When the directory Dispatcharr passes differs from the one the plugin resolved, the plugin names the resolved directory in a warning. On the first start after an upgrade the plugin copies the files it used to keep under /data into that folder. The copy never deletes, renames or edits an old file, and a file already in the data folder is left as it is. The copy is recorded in migrated.json in the data folder.

Inside the data folder:

- channel_mapparr_loaded_channels.json: the last channel list the plugin loaded.
- channel_mapparr_progress.json: the progress of the running or last action, read by Show Status.
- channel_mapparr_m3u_import_results.json: the results of the last M3U import.
- channel_maparr_rename_counts.jsonl: the Channels Renamed tally, one line per run that renamed a channel. It is append only.
- logo_backups/: the logos that Replace Logos (tv-logos) replaced, saved before each real run changes anything.

Outside the data folder:

- /data/plugins/_shared/newsflasharr/channel-mapparr/: the emailed reports that Newsflasharr attaches. Newsflasharr reads them from there.
- /data/exports/: the CSV exports. Seven plugins share this folder, and the plugin deletes only its own exports from it.
- /data/channel-mapparr/report_count.json: the count of reports built, which Newsflasharr's Show Status reads at that path, so it stays there.

Delete data on uninstall removes the data folder, with the tally in it. It does not remove the shared reports folder or /data/exports. Once migrated.json shows no failed copy, the old /data files can be removed by hand, provided no old file has changed since the time recorded in migrated.json, because a process still running the previous version keeps writing them.

## Documentation

| Document | What it covers |
| :--- | :--- |
| **[User guide](docs/USER-GUIDE.md)** | Step-by-step walkthroughs: a first run, scoping which channels are touched, how OTA names are built, and setting up emailed reports end to end. |
| **[Changelog](docs/CHANGELOG.md)** | What changed between versions, and why. |
| **[Development notes](docs/DEVELOPMENT.md)** | How the plugin is put together and how to run the tests. |
| **[Open work](docs/TODO.md)** | Known gaps and planned improvements. |

## Disclaimer

**Channel Mapparr provides no television content of any kind.** It supplies no channels, no
playlists, no streams, no electronic programme guide data and no provider accounts, and it
contains no list of where to obtain any of those. It renames and organizes channel entries that
already exist in **your** Dispatcharr installation, matching them against bundled reference data:
curated per-country channel lists and a table of United States broadcast station callsigns
published by the Federal Communications Commission.

The plugin never contacts a media provider. It never opens, fetches, decodes, records, restreams
or redistributes any stream. It reads stream *names* to match them, and never the streams
themselves. The outbound connections it makes are to GitHub, only when you run **Apply Per-Channel Logos**, which fetches a public list of logo filenames. Emailed reports, if you enable
them, are handed to the Newsflasharr plugin, which sends them to destinations **you** configured.

**You are responsible for what you connect Dispatcharr to.** Whether a particular provider,
subscription, playlist or stream is lawful for you to use depends on your agreement with that
provider and on the law where you live. Use only sources you are authorised to use. Nothing in this
project is intended to enable, encourage or assist access to content you have no right to access.

All product names, channel names, network names, callsigns, trademarks and registered trademarks
mentioned in this project or appearing in its examples or bundled reference data are the property
of their respective owners. This project is an independent, community-built plugin. It is not
affiliated with, endorsed by, or sponsored by any television network, broadcaster, streaming
service or IPTV provider, and it is not affiliated with the Dispatcharr project beyond being a
plugin written for it.

## License
This plugin integrates with Dispatcharr's plugin system and follows its licensing terms.
