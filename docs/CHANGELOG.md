# Channel Maparr Changelog

## 1.26.3611706 (2026-12-27)

### Removed

- **Usage reporting is gone.** The plugin no longer sends a work total or a random install id anywhere, and the "Share anonymous usage counts" setting is removed. The server that received the reports no longer accepts them, and its stored data was deleted. This answers the Hub audit issue (Dispatcharr/Plugins#722).

### Fixed

- **A channel is now matched to the same name on every run.** Many channel database entries differ only by a tag, such as "AXS TV" and "AXS TV (SD FEED)". The plugin picked one of them in an order that changed each time Dispatcharr started, so Rename Channels could propose a different name for the same channel. The entry spelled exactly like the channel now wins, then the same text in another letter case, then the entry with the fewest tags in parentheses, then the shortest.
- **A saved pick list always applies.** If the settings form could not be built when the plugin loaded, a run could use older text values for the seven pick-list settings, Channel Groups to Ignore among them.

### Changed

- **516 channels added to the Australia, Canada, Spain, United Kingdom and United States databases**, which makes about 43,100 channels in 13 countries. No existing entry was removed or changed.

## 1.26.3302105 (2026-11-26)

This release answers the Hub storage audit issue (#616).

### Changed

- **The rename tally survives a failed first copy.** Each old tally line is counted once, and a copy that failed on the first start is caught up in the same process. The Channels Renamed badge also no longer leaves out lines an older worker wrote after the move.
- **Files the plugin writes are readable by its owner only.** The data files, the logo backups and their folders are created with owner-only permissions.
- **Reports default to the shared Newsflasharr folder.** Where no report location is set, reports now go to `/data/plugins/_shared/newsflasharr/channel-mapparr/`, not the old `/data/channel_mapparr_reports`.
- The README and the user guide name the plugin's data folder. It follows the slug Dispatcharr assigns the plugin, or its folder key when it has none.

## 1.26.3301541 (2026-11-26)

GitHub release: https://github.com/PiratesIRC/Dispatcharr-Channel-Maparr-Plugin/releases/tag/1.26.3301541

### Changed

- **Channel Mapparr keeps its private files in Dispatcharr's per-plugin data folder.** On Dispatcharr 0.34 the loaded channel list, the progress and M3U import results files, the Channels Renamed tally, the logo backups and the usage reporter's install id move from `/data` to `/data/plugins/_data/<plugin key>/`, and the reports Newsflasharr attaches move to `/data/plugins/_shared/newsflasharr/channel-mapparr/`. The first start on this version copies the old files across, leaves them in place and records the copy in `migrated.json`. Remove the old files by hand only once `migrated.json` lists no failed copy and no old file has changed since the time it records. CSV exports stay in `/data/exports/`. Delete data on uninstall removes the data folder, with the tally and the install id in it.
- The README has a new section, "Where Channel Mapparr keeps its files", that lists each file.

## 1.26.3262133 (2026-11-22)

GitHub release: https://github.com/PiratesIRC/Dispatcharr-Channel-Maparr-Plugin/releases/tag/1.26.3262133

### Changed

- **Import M3U Streams and Create Channels From Streams report their real result on Dispatcharr 0.34.** Both now run as Dispatcharr tasks, so the task banner turns green or red with the plugin's own message when the run ends, and the plugin page's Tasks list shows the percentage while it runs. A Plugins page reload waits until a running action finishes. On Dispatcharr 0.33 they run in the background as before.
- **Report and CSV file names use Dispatcharr's time zone** instead of UTC, and so does the CSV "Generated" line.

### Fixed

- **A stream is no longer matched to a station of another network.** Many stations carry a second network on a subchannel under the same call letters, so a stream such as "US FOX 44 (WEVV DT2)" could be attached to, or create a channel named for, a CBS station. A stream that names a network is now refused for a station whose primary network is a different one. A market name such as "[CHARLESTON]" that fits more than one station still resolves to nothing, and a network listed in Networks to Skip still excludes the station the call letters name.
- **A channel number written straight after the network, as in "ABC7 [CITY]", is now read.**

## v1.26.3251925 (November 21, 2026)

GitHub release: https://github.com/PiratesIRC/Dispatcharr-Channel-Maparr-Plugin/releases/tag/1.26.3251925

### Fixed

- **Import M3U Streams no longer creates an empty channel for a stream that was deleted during the run.** The action reads the matched streams once at the start. When one of them was deleted before the action reached it, the action still created its channel and added it to every channel profile, and only then noticed the stream was gone, so the channel was saved with no stream attached. The next imported channel was also given the same channel number. A deleted stream is now skipped before anything is created, with a warning in the log, and uses no channel number.

## v1.26.3251847 (November 21, 2026)

GitHub release: https://github.com/PiratesIRC/Dispatcharr-Channel-Maparr-Plugin/releases/tag/1.26.3251847

### Changed

- **This version requires Dispatcharr v0.34.0 or later.** The settings page now uses the collapsible sections and pick lists that Dispatcharr added in v0.34.0. The Hub listing states the same minimum, so an older Dispatcharr is not offered this version.
- **The settings page is divided into collapsible sections**, and the long help texts are split into short titled paragraphs below each setting. The four sections most installs never change (Import M3U Streams, Create Channels From Streams, Emailed Reports and Anonymous Usage Counts) start closed.
- **Seven settings that used to be comma-separated text are now pick lists:** Channel Databases, Channel Groups to Process, Channel Groups to Ignore, Category Organization Groups, M3U Group Filter, Category Filter and Stream Groups to Seed From. You choose from the countries, groups or categories that exist instead of typing names, so a misspelt group can no longer be saved. Your current values are carried over and shown as already picked the first time you open the page.

### Added

- **Channel Groups to Process and Channel Groups to Ignore offer prefix patterns.** The top of each list holds one pattern per group-name prefix, the text up to and including the first colon or bar, so a group named US| CBS offers US|*, which picks every group whose name starts with US| in any letter case. Each pattern shows how many groups it matches, and it also covers a matching group added later. A wildcard you saved before, such as PPV*, stays in the list and keeps working.

### Fixed

- **Channels created by Import M3U Streams and Create Channels From Streams now appear in Dispatcharr's output.** Dispatcharr outputs a channel only when it belongs to a channel profile, and these two actions created channels that belonged to none, so the channels existed but no client could see them. Both actions now add each new channel to every channel profile, enabled, which is what Dispatcharr does when you create a channel by hand. Channels created by an earlier version stay out of every profile until you add them to one on the Channels page.

## v1.26.2971911 (October 24, 2026)

GitHub release: https://github.com/PiratesIRC/Dispatcharr-Channel-Maparr-Plugin/releases/tag/1.26.2971911

### Fixed

- **Anonymous usage counts now send from installs made from a release zip or the Plugin Hub.** Before each report the plugin reads its own settings to check the "Share anonymous usage counts" setting, and it looked for them under a fixed name that matches only a folder copied by hand. Dispatcharr names the settings after the install folder, which is channel_maparr for an imported release zip and channel_mapparr for a Hub install, so on those installs the plugin found no settings and sent nothing. That is why the Active Installs badge showed 1 and Channels Renamed showed 0. The plugin now uses the name of the folder it is installed in. Nothing else about what is sent has changed, and unticking the setting still stops it.

## v1.26.2911354 (October 18, 2026)

GitHub release: https://github.com/PiratesIRC/Dispatcharr-Channel-Maparr-Plugin/releases/tag/1.26.2911354

### Changed

- **The M3U Source setting's default now skips M3U accounts that are disabled in Dispatcharr.** It used to read every stream, including streams from accounts you had switched off, so Import M3U Streams and Create Channels From Streams could use them. The option is now called "All active sources (disabled accounts skipped)". Streams that belong to no M3U account are still read. A disabled account you pick by name is still read, and the dropdown marks it as disabled. Suggested by a user.

## v1.26.2901846 (October 17, 2026)

GitHub release: https://github.com/PiratesIRC/Dispatcharr-Channel-Maparr-Plugin/releases/tag/1.26.2901846

### Fixed

- **Matching actions no longer pause the rest of Dispatcharr while they prepare.** Before matching, each action prepares every stream and database name once, and that step never paused for other work: on an installation with about 24,000 streams it held the Dispatcharr worker for over a second, so other requests and streams served by that worker waited. It now pauses every 500 names, so the worker keeps serving. Match results are unchanged.

## v1.26.2901605 (October 17, 2026)

GitHub release: https://github.com/PiratesIRC/Dispatcharr-Channel-Maparr-Plugin/releases/tag/1.26.2901605

### Fixed

- **Cancelling Import M3U Streams ended in an error.** Stopping the import part way through raised an error instead of reporting how many channels it had created before the stop. It now returns the "Import cancelled" message with that count, and saves no results file for the partial run.

### Changed

- The release archive now carries signed build provenance. Check a downloaded copy with `gh attestation verify Channel-Maparr.zip -R PiratesIRC/Dispatcharr-Channel-Maparr-Plugin --signer-workflow PiratesIRC/Dispatcharr-Channel-Maparr-Plugin/.github/workflows/ci.yml`.

## v1.26.2881225 (October 15, 2026)

GitHub release: https://github.com/PiratesIRC/Dispatcharr-Channel-Maparr-Plugin/releases/tag/1.26.2881225

### Added

- **Replace Logos (tv-logos).** A new red action that runs the tv-logos match on every channel in Channel Groups to Process, including channels that already have a logo, and replaces that logo when the repo has a match. It uses the country codes from Channel Databases and the Match Sensitivity threshold; Exact is the safest choice, because lower thresholds accept some wrong logos. A channel with no match keeps its logo. With Dry Run on it writes channel_mapparr_logo_replace_preview_<time>.csv to /data/exports, listing each channel's current logo, the new one and the outcome. A real run first saves every changed channel's previous logo ID to /data/channel_mapparr_logo_backups and changes nothing if that file cannot be written. No action reads the backup back yet. Apply Per-Channel Logos is unchanged in this respect: it still touches only channels with no logo.
- **Broadcast station logos.** A channel named in the OTA station format, such as "CBS - AL Birmingham (WIAT)", is looked up by callsign in the tv-logos us-local folder, which this plugin did not read before. The file must also name the channel's network, so a station's old affiliation is never used. When tv-logos has no file for the station, a channel with no logo gets its network's logo instead. For CBS the only network logo tv-logos has is a white one, cbs-logo-white-us.png. On one installation this gave 271 of 305 logo-less US channels a logo: 127 station logos and 144 network logos.
- **EPG logo fallback.** Both tv-logos actions now give a channel with no logo and no tv-logos match the icon of the EPG entry it is mapped to, when that entry has one. A channel that already has a logo never gets an EPG logo.
- **Wildcards in Channel Groups to Process.** The setting now accepts * and ? like Channel Groups to Ignore, matched without regard to case, so US:* selects every group whose name starts with US:. A name without a wildcard must still match exactly, including case. Category Organization Groups still takes exact names only, because it can name groups that Organize by Category has yet to create.

### Changed

- **Better tv-logos matching.** A hyphen between a letter and a digit in a filename no longer costs the match, so E4, Film4, ITV2 and 4seven find e-4, film-4, itv-2 and 4-seven. A channel ending in +1 gets the repo's -plus logo (ITV2 +1 used to get the ITV1 logo) and falls back to the plain channel's logo. Network, Channel and TV are now stripped from filenames as well as channel names, so Food Network and Discovery Channel match. On 181 UK channels at Exact, matches went from 97 to 135.
- A Dry Run of either tv-logos action now counts each new Logo catalog entry once. It counted one per channel, so a run where many channels share a network logo reported far more new entries than a real run creates.

## v1.26.2840039 (October 11, 2026)

GitHub release: https://github.com/PiratesIRC/Dispatcharr-Channel-Maparr-Plugin/releases/tag/1.26.2840039

### Added

- **Poland channel database.** PL_channels.json adds 382 Polish channels in 13 categories, contributed by grandfso in pull request #14. Add PL to Channel Databases to match against it; Apply Logos looks for Polish logos in the tv-logos poland folder. Twelve of its names are spelled with the Polish letter L with stroke, and a provider name that writes that letter as a plain L does not match them yet.

### Changed

- The plugin description now says 13 countries and about 42,600 channels; it said 11 countries.

## v1.26.2832116 (October 10, 2026)

GitHub release: https://github.com/PiratesIRC/Dispatcharr-Channel-Maparr-Plugin/releases/tag/1.26.2832116

### Added

- **Channels Renamed tally and anonymous usage counts.** The plugin now keeps a tally of renames in /data/channel_maparr_rename_counts.jsonl: one count for each channel whose name Rename Channels or Tag Unknown Channels actually changes (a re-run that changes nothing, a preview and a Dry Run count nothing). A new setting, Share anonymous usage counts, in its own section at the end of the settings and on by default, sends the Channels Renamed total and a random install id to the plugin author's counter at plugin-stats.dpas.workers.dev, so the README badges count every install. It sends when an action finishes, at most once an hour after a successful send, or ten minutes after the last successful send when a run has just renamed channels. No names, channels, URLs or settings are sent. Untick it to stop; this install's figures are deleted from the server the next time an action runs. The count starts at zero on every install. Details: README, Anonymous usage counts.

### Changed

- The README and user guide now name this HTTPS request; they previously said the only outbound connection was GitHub.

## v1.26.2481147 (September 5, 2026)

GitHub release: https://github.com/PiratesIRC/Dispatcharr-Channel-Maparr-Plugin/releases/tag/1.26.2481147

**Housekeeping for the CSV exports, and a pass over everything this plugin puts in front of you.**
Nothing here changes which channel matches which name.

### Delete CSV exports after a number of days

A new setting, **Delete CSV Exports Older Than (Days)**, defaults to `0`, which keeps every file.
Set it to a positive number and this plugin's own exports older than that are deleted immediately
after each new export is written, rather than on a schedule, so the directory stays bounded whenever
files are being written and nothing is removed on a day you do not run the plugin.

`/data/exports` is shared with several other plugins. Only files named `channel_mapparr_*.csv` are
ever considered, matched on both the name and the extension. The file just written is never deleted,
and at least one of this plugin's files always survives, so a small number cannot empty the
directory. A value that cannot be read as a number deletes nothing and says so in the container log,
rather than silently behaving like the default. **Clear CSV Exports still deletes all of them**,
whatever this setting says.

### The settings form is divided into sections

Six headings now group the settings: Matching and Scope, Import M3U Streams, Create Channels From
Streams, Names Tags and Logos, Run Behaviour and Housekeeping, and Emailed Reports. Each says what
its section governs and one thing the field labels do not.

**Norway is now offered.** A Norwegian channel database has shipped for some time and the setting
listed only eleven country codes, so nobody had reason to type `NO`.

**Delete CSV Exports Older Than (Days) sits with Dry Run Mode and Rate Limiting**, not among the
Create Channels From Streams settings where it first landed. Its identifier is unchanged, so a saved
value is unaffected.

### Button colours mean one thing

Colour now tracks what pressing a button can do to your channels:

- **Red**, and a confirmation dialog: replaces a value on channels that already exist, and this
  plugin cannot put the old value back. Rename Channels and Organize by Category.
- **Orange**: writes data or clears state, but replaces nothing.
- **Green**: runs an operation that writes no channel data.
- **Cyan**: sends something outward.
- **Blue**: reads and reports.

Previously Clear CSV Exports was the only red button, and it deletes no channel data at all, while
Rename Channels was green and Create Channels From Streams was blue. The user guide has a section
explaining the scheme.

Nothing this plugin does deletes a channel or a stream. The two logo actions select only channels
with no logo set, so neither can overwrite artwork you chose; that is why they are orange.

### The top of every CSV export

The commented preamble that opens each export now says what the file is, tells you to skip the
commented lines on import, and states what the run did before it lists the settings it used.

**Six settings were printed under names the settings page stopped using in v1.26.1001200.** The
preamble carried its own copy of the labels, written for v0.5.0 and never updated, so it named, for
example, "Suffix for Unknown Channels" for a setting the page calls "Unknown Channel Suffix". The
labels are now read from the settings themselves and cannot drift again.

Also corrected in the preamble: a setting that is off now reads `No` rather than `(not set)`, which
read as though it had never been configured; ten settings that were missing entirely are recorded,
including Match by Market When No Callsign; a choice is shown as the page words it rather than as
the value stored behind it; and the match sensitivity line says which direction is stricter.

### Show Status

Four of the five operations that report progress had no readable name and displayed their internal
identifier, so a run of Apply Per-Channel Logos reported itself as `apply_tv_logos`. All five are
named now. The message shown before anything has run also named a button that does not exist.

### Corrections to the documentation

The user guide named three settings by labels the settings page retired in v1.26.1001200. The
README and the user guide both said the bundled broadcast station table holds 1,915 stations; it has
held 6,839 since v1.26.2221915. Organize by Category described itself as running in the background,
which it has never done.

## v1.26.2291823 (August 17, 2026)

GitHub release: https://github.com/PiratesIRC/Dispatcharr-Channel-Maparr-Plugin/releases/tag/1.26.2291823

**A bracketed, parenthesized or regional group in the middle of a channel name no longer glues its
neighbours together.** The same defect fixed for quality tags in v1.26.2241315, in a different
pattern list of the same method: the loop that removes regional feed markers, geographic tags and
parenthesized groups replaced each match with an empty string, and the regional and parenthesis
patterns also consume the whitespace flanking the match, so a group in the middle of a name joined
the words either side of it. `Big Ten Network (Southern California) Alternate` became
`Big 10 NetworkAlternate`, `Penthouse (TEN) On Demand` became `PenthouseOn Demand`, and
`Spectrum News (New York) Rochester` became `Spectrum NewsRochester`. A glued name matches nothing,
and a user ignore tag, which is applied with a word boundary, cannot reach the glued word either.

The loop now substitutes a space, and the rule that strips a leading `The` is anchored `^\s*The\s+`
so it still fires when a removed prefix leaves a leading space. A group at the start or end of a
name leaves an edge space, which the existing whitespace cleanup removes.

The shared matcher component received the same correction on 2026-08-16 and this release also
carries that re-vendored copy, but the component's version never runs here: this plugin overrides
`normalize_name` outright, so the fix had to be made in this plugin's own code. This release fixes
the copy that actually executes.

Measured over all 32,603 distinct channel, stream and guide names in a live Dispatcharr database:
2,438 normalize differently, every one a pure space insertion, zero letter changes, and zero names
newly normalizing to nothing. The count is large because the parenthesis pattern removes every
mid-name parenthesized group, including callsigns such as `(KMOV)`.

## v1.26.2241315 (August 12, 2026)

GitHub release: https://github.com/PiratesIRC/Dispatcharr-Channel-Maparr-Plugin/releases/tag/1.26.2241315

**A quality tag in the middle of a channel name no longer glues its neighbours together.** Every
pattern in the quality-tag list also consumes the whitespace flanking the tag, and the tag was
replaced with an empty string, so the whitespace went with it. At the start or end of a name that is
harmless, because the leftover edge space is stripped later. In the middle it joined two words that
were never one: `SKY NEWS FHD rec` became `SKY NEWSrec`, `CNN [HD] USA` became `CNNUSA`, and
`CNBC HD Canadian Feed` became `CNBCCanadian Feed`. A glued name matches nothing.

It also made a user's own escape hatch useless. A custom ignore tag is applied with a word boundary,
and there is no boundary inside `NEWSrec`, so someone who added `rec` to Ignored Tags saw it do
nothing on exactly the names this had damaged.

**Every released version up to and including v1.26.2241232 contains this defect**, including the
ones published to the Dispatcharr Plugin Hub.

The shared matcher component has substituted a space since it was fixed there, but this plugin is a
partial subclass that overrides `normalize_name` outright, so the shared version never ran here and
re-vendoring the component could not deliver it. Neither existing gate could catch that: the
component parity gate pins the vendored file, which was correct, and the matcher drift gate pins
this plugin's own output, which did not change. The fix is therefore duplicated here deliberately,
with a comment saying so.

Measured across the 42,246 channel names in the shipped databases: 128 normalise differently, 0.30%.
Two of the 284 frozen golden entries move, both `TNT UHD RAW`, from `TNTRAW` to `TNT RAW`. Ten of
the 128 changes do more than insert a space, because spacing lets the existing end-of-name
`TV`/`Channel` stripping reach a word the glue had hidden: `RBW HD TV` now gives `RBW` rather than
`RBWTV`. Two names, `4K TV` and `Slow TV`, now normalise to nothing at all; both previously gave
`TV`, so they already collided with each other, and a name that normalises to nothing matches
nothing in either direction, which is pinned by a test.

## v1.26.2241232 (August 12, 2026)

GitHub release: https://github.com/PiratesIRC/Dispatcharr-Channel-Maparr-Plugin/releases/tag/1.26.2241232

**Create Channels From Streams can be told to skip whole networks.** A new setting, **Networks to
Skip When Creating Channels**, takes a comma-separated list. A station carrying one of those
networks is reported and skipped rather than created, and the preview export lists it under
`skip, network excluded` so it is visible rather than silently missing.

Two signals decide it, because neither is enough on its own. Measured on one installation: of the
14 Telemundo stations reachable from the provider stream names, 13 carry a Telemundo affiliation on
their FCC record while KUAN carries an empty one and is identifiable only from the word in its
stream name. The affiliation is read through `station_affiliation.py`, which parses that free text
properly, rather than a substring test, because the FCC field is not maintained to a standard.
This is the first thing in the plugin to call that module.

Excluded stations are kept separate from unresolved ones. A station that resolved and was filtered
out by choice is a different fact from a name nothing could make sense of, and folding the two
together would hide a filter matching more than its author intended.

**It reads what a station is, not what it carries.** The first version of the filter read every
network named in a station's affiliation field, and a dry run then excluded 21 stations of which 6
were not Telemundo at all: WSOC is ABC, KZTV, KWTX and KIRO are CBS, WFOX and KMVU are FOX, and each
merely runs Telemundo on a subchannel. It now reads the station's primary network. Six real
affiliation strings from the shipped station table are pinned as test cases.

## v1.26.2241126 (August 12, 2026)

GitHub release: https://github.com/PiratesIRC/Dispatcharr-Channel-Maparr-Plugin/releases/tag/1.26.2241126

**Broadcast channels that state a market instead of a callsign now match, and streams that have no
channel can be turned into channels.** This release also carries v1.26.2221915, which was developed
and deployed on August 10 but never released, so the station table rebuild described under that
heading below reaches the public for the first time here.

### New

- **Match a station by market city and channel number.** A provider name such as
  `US: FOX 13 HD [SEATTLE]` or `US: FOX NET [ABILENE TX]` states a market and a channel number but
  no callsign, and matched nothing. `Channel-Maparr/market_index.py` reads the market out of the
  name and resolves it against the station table in two stages: first among the stations licensed
  to that community, then, when that community has no station carrying the network, among the
  stations of that state on that channel number. A station is returned only when exactly one fits.

  This is off by default. Turn on **Match by Market When No Callsign** to use it. Measured against
  1,190 real provider names in the nine network stream groups on one installation: 997 already
  matched by callsign, 193 did not, and this resolves 62 of those 193, with none wrong on
  inspection. Eight come from the second stage, where the station serves the market from a
  neighbouring town, so Seattle resolves to KCPQ in Tacoma, San Francisco to KTVU in Oakland, Las
  Vegas to KVVU in Henderson, Charlotte to WJZY in Belmont and Raleigh to WTVD in Durham.

  Two refusals are deliberate. An ambiguous market is left alone rather than guessed at, so
  `FOX 43 HD [HARRISBURG]`, where three states have a Harrisburg, resolves to nothing. A name
  carrying `PLUS` or `XTRA` is left alone too, because those name a sister station rather than the
  market's main one: `FOX 9 PLUS` in Minneapolis is WFTC, not KMSP.

- **Create Channels From Streams**, a new action. It finds streams in chosen stream groups that are
  not attached to any channel, resolves each to a broadcast station, and creates one channel per
  STATION in a chosen existing channel group. This is a different job from Import M3U Streams,
  which creates one channel per STREAM and tells duplicates apart with a suffix; a provider that
  carries each station once per M3U account gives four channels for one station that way, where the
  usual layout is one channel holding the four streams.

  It attaches no streams, leaving each new channel as a target for a stream matcher to fill in. It
  refuses before doing anything when the source groups or the target group are unset, when the
  target group does not exist, when more than one channel group carries that name, or when the
  target is in Channel Groups to Ignore. A name a channel already uses is skipped, so running it
  twice does not duplicate anything. Dry Run exports a CSV preview and creates nothing.

### Fixed

- **The network was read wrongly when a provider prefix is a word rather than a country code.** The
  pattern that strips a leading prefix before the colon accepted two or three letters only, so a
  name beginning `CITY: PBS KETC ST. LOUIS` read as stating no network, and the station took the
  affiliation on its FCC record rather than the network the name states. Four provider groups use a
  word as the prefix. Measured on one installation: 1,257 stream names carry one of them directly
  ahead of a network name.

- **A station record the FCC gets wrong can now be corrected.** `networks_supplemental.json` loads
  after the main station table and cannot override it, so it can add a station but never correct
  one. `scripts/networks_corrections.json` is read while the table is rebuilt and overwrites named
  fields on an existing record, stamping that record with a note saying what changed and why. Each
  correction names the value it believes it is replacing and is skipped and reported when that no
  longer matches, so a correction the FCC has since made unnecessary cannot silently overwrite
  newer data. The first entry gives WBMA-LD, the ABC station for Birmingham, Alabama, the
  affiliation and channel number the FCC dump leaves empty, so `US: ABC 33/40 HD [BIRMINGHAM]`
  resolves where it previously resolved to nothing.

### Tooling

- `scripts/build_networks_json.py`, the station table rebuild script, could not be parsed by Python
  3.11. Ten of its print calls reused the outer double quote inside an f-string, which only became
  legal in Python 3.12. Nothing imported the script before, so nothing had ever parsed it on 3.11.

- `tests/test_package_inventory.py` pins every file the plugin ships, because this plugin is a
  standard Plugin Hub listing whose source is copied file by file, so a module added here and not
  copied there is absent from every Hub install. Two files added recently are imported at module
  level, so their absence stopped the plugin loading at all.

## v1.26.2221915 (August 10, 2026)

Developed and deployed on August 10 and not released separately. It reaches the public in
v1.26.2241126 above.

**The FCC station table is rebuilt from the source the FCC actually maintains, and grows from
1,915 stations to 6,839.** `Channel-Maparr/networks.json` is the only source of over the air
station matches, and the copy that shipped until now carried full power stations only. Every low
power station a provider carries was therefore unmatchable: a stream named `US: CBS 23 (WIFR-LD)
ROCKFORD HD` produced nothing at all. Measured against real provider stream names that failed
before this change, 12 of 14 now resolve, including WBND-LD South Bend, KSWL-LD Lake Charles,
WECP-LD Panama City, WIFR-LD Rockford, KBNZ-LD Bend, WYFX-LD Youngstown, WZAW-LD Wausau, KQFX-LD
Columbia, WSVF-CD Harrisonburg and KJNB-CD Jonesboro.

The table is now built by `scripts/build_networks_json.py` from the FACILITY table of the FCC
Licensing and Management System, which the operator downloads by hand. Five rules decide what goes
in, and each exists because of something measured in the data rather than assumed:

- Licensed television services only. The FCC republishes a cancelled licence with a `D` prepended
  to its callsign, and 43 such dead records were in the previous file.
- Every licensed record that names a network, 2,137 of them.
- Licensed records that name no network, 4,673 of them, unless the base callsign already belongs
  to a station that does name one. Only 2,232 of the 180,831 records name a network at all, so a
  network-only rule silently excludes the low power stations providers carry. A stream that states
  its own network still names such a station correctly. The collision guard skips 34 records that
  would otherwise shadow a real affiliate, such as an unaffiliated `KAAS-LP` displacing `KAAS-TV`,
  which carries FOX.
- No station the previous file had is dropped unless its licence is cancelled. 29 are carried over
  and marked with a field saying why.
- A specific network is never replaced by a vague one. The FCC record calls KTVU `Independent`
  although it is a Fox owned and operated station, and WANF `Independent` although it carries CBS.
  15 affiliations were kept from the previous file for that reason.

**A parser for the network affiliation field.** `Channel-Maparr/station_affiliation.py` turns that
free text field into an ordered list of networks. It exists because the field is not one network:
it can read `ABC (9.1), Telemundo (9.2), GetTV (9.3). Comet (9.4)`, and code that asks whether a
station is Telemundo with a substring test gets the wrong answer for six ABC, CBS and FOX stations
that merely carry it on a subchannel. The parser handles semicolons, which affect 26 records, and
keeps network names containing an ampersand whole, which affects 9.

**Organize by Category no longer builds a lookup that could never match.** Both of its paths built
a map from callsign to category out of the station table. No record in that table carries a
category, so the map was always empty and every over the air channel fell through to matching by
name against the premium databases. The map, its per channel lookup and the station match that fed
it are removed. Behaviour is unchanged. The branch is deliberately not made to work: the only
category value the over the air path has is the single word Broadcast, so populating it would move
every over the air channel into one group with that name.

**The station table has structural tests.** `tests/test_station_table.py` checks required keys,
unique uppercase callsigns, valid state codes and channel numbers, that every affiliation parses to
at least one network, and that a named set of stations is present.

**A supplemental station file.** `Channel-Maparr/networks_supplemental.json` records what the FCC
data does not give. It currently holds one record: the Atlanta CBS station changed its callsign
from WGCL to WANF and the FCC no longer lists WGCL anywhere, but providers still label the stream
with the old callsign.

Known and not fixed: a provider stream naming a market with no callsign, such as
`US: ABC 33/40 HD [BIRMINGHAM]`, still does not resolve. Nothing in the name can be matched against
until matching by market city and channel number is built.


## v1.26.2170831 (August 5, 2026)

GitHub release: https://github.com/PiratesIRC/Dispatcharr-Channel-Maparr-Plugin/releases/tag/1.26.2170831

This is the released version. It contains its own change plus the two entries below it,
v1.26.2170811 and v1.26.2170748, which were developed and deployed the same day and never got
releases of their own. Upgrading from v1.26.2141433 gets all three.

**The report footer now credits Newsflasharr, the plugin that emails it.** Newsflasharr already
wrote that credit into the body of the email; carrying it in the page as well means it survives
the page being saved, forwarded, or opened from disk with no mail around it. The sibling Lineuparr
plugin already did this and Channel Maparr did not.

The line reads "Emailed copies of this report are delivered courtesy of Newsflasharr". The wording
is about emailed copies rather than about the copy in front of you, on purpose: a report read
straight from the report directory was never delivered by anything, and a page thanking a
deliverer that had not run would be saying something untrue about itself.

The footer also now names the plugin and puts the source and issue links on one line.

Nothing else changed, and the page still fetches nothing from the network. The set of addresses
the page may link to is pinned by a test, so a link cannot be added to the footer without somebody
deciding to add it to that list as well.

## v1.26.2170811 (August 5, 2026)

**The HTML report looks different. It says exactly the same things.** No column was added,
removed or renamed, and no number changed. This is presentation only.

- **The rows now sit in a section that starts collapsed.** The page opens as an index: the title,
  the run summary, then one closed section headed with a coloured dot, the word Results and the
  row count. Click the heading to expand it. The section uses the browser's own disclosure
  element rather than JavaScript, so a mail client that does not support it shows everything
  expanded instead of hiding it. Because a collapsed section is invisible to find-in-page in some
  browsers, the section says so.
- **Every colour now comes from a named token, with a matching value for dark mode.** Four
  consequences you may notice: the light and dark themes are now consistent with each other;
  **zebra striping on table rows now appears in both themes**, where before it was declared for
  dark mode only and the two themes rendered visibly different tables; text that used to be faded
  with transparency now uses a measured grey, which keeps its contrast readable whatever it sits
  on; and spacing comes from one scale instead of fourteen hand-picked values.
- **The logo now appears beside the title**, embedded in the page so it still shows when the
  report is opened from disk or read as an email attachment. **This adds one file to the plugin,
  `logo_report.png`**, which is a smaller copy made for this purpose. The plugin card's own logo
  is unchanged. The report grows by about 16 KB; embedding the existing card logo would have
  added 288 KB, which is seven times the size of a whole report.
- **A footer links to the project and its issue tracker.** Nothing is fetched from the network:
  the page requests no stylesheet, font or image from anywhere, exactly as before.

The report is still one self-contained file, still sortable by clicking a column heading, and
still carries the same note about what is and is not included in it.

## v1.26.2170748 (August 5, 2026)

**Channel Maparr now publishes a count of the reports it has built, so the Newsflasharr plugin's
Show Status action can display it.** Newsflasharr already lists every plugin that sends it
reports; until now this plugin appeared in that list with no number beside it, because it did not
write the file the number comes from.

- **New file: `/data/channel-mapparr/report_count.json`**, containing one key, `reports_built`,
  holding one non-negative integer. It is written atomically, so a reader never sees a partial
  file, and it is private to the account the plugin runs as.
- **The number counts report BUILDS, not emails and not deliveries.** One increment means one HTML
  file and one CSV file were both written to disk. Two consequences worth knowing: if the report
  format is set to Both, one build sends two emails, so this number will be half the number of
  emails you received; and a report that was built but whose email later failed still counts,
  because the file was written.
- **A build that failed to write does not increment it.** That is the point of the file. The
  report writer reports a failure rather than raising, so without this rule a failed publish would
  be indistinguishable from a successful one.
- **Nothing else changes.** The counter cannot fail a report run: if it cannot be written, the
  report is still built and the email is still queued, and the reason is written to the
  Dispatcharr log as a warning.

Note for anyone verifying this by hand: do not create `/data/channel-mapparr` yourself.
`docker exec` runs as root by default, and a root-owned directory there can never be written by
the plugin afterwards. Let the plugin create it.

## v1.26.2141433 (August 2, 2026)

GitHub release: https://github.com/PiratesIRC/Dispatcharr-Channel-Maparr-Plugin/releases/tag/1.26.2141433

This release adds emailed reports, delivered by the Newsflasharr plugin, as an HTML page and a
CSV built specifically for sending. It also documents the plugin properly for the first time: a
task-oriented user guide, a disclaimer, and a screenshot of what an emailed report looks like.
The three entries below cover the work in the order it was done.

### Documentation

- **New [user guide](USER-GUIDE.md)**, task-oriented rather than reference: a first run, what Dry
  Run actually changes, how to scope which channels are touched, how broadcast station names are
  built, what to do when a channel will not match, and a full walkthrough for setting up emailed
  reports including the Newsflasharr routing rule that is otherwise invisible when missing.
- **The README gained a Documentation table, a Disclaimer, and a screenshot** of an emailed report
  built from invented data.
- **Corrected a stale README entry**: it documented a version cache file at
  `/data/channel_mapparr_version_check.json`. The self-update check was removed in v1.26.2071908
  and nothing writes that file now. Any copy on your installation is left over and can be deleted.
- The Settings Reference, action list and File Locations sections now include the emailed-report
  settings, the **Email Report Now** action, and `/data/channel_mapparr_reports/`.

### Sorting

**The HTML report's table can now be sorted by clicking a column heading.** Requested by the
operator. Click a heading to sort by it, click again to reverse, or move focus to it and press
Enter. An arrow on the heading shows which column is sorted and in which direction.

- **Numbers sort as numbers.** Channel Number 10 comes after 2, not before it, which is what a
  plain text comparison would give. Text sorts ignoring letter case.
- The comparison reads a `data-v` attribute carrying the same value the cell displays, so what is
  sorted is always what is shown.
- **The script is embedded in the page and requests nothing from anywhere.** The report is opened
  from a file path or from a mail attachment, where an external request would not resolve and
  would disclose that the report had been opened.
- **Sorting is an addition, not a requirement.** Every row is in the page markup, so a reader
  whose mail client strips scripts still sees the whole table and simply cannot reorder it. The
  page says so in its own footer. In practice sorting works when the attachment is saved and
  opened in a browser, which is the ordinary way to read an HTML attachment.

**The sorting is tested by running it, not by looking at it.** A test that only checks a script
tag is present would pass for months while proving nothing. `tests/report_sort_harness.js` builds
a minimal document model from the real rendered page and runs the shipped script in Node, then
checks the row order that comes out. It is skipped when Node is absent, so it is a local safety
net rather than a build gate, and `tests/test_reports.py` still covers the markup everywhere. The
harness carries its own control: a second test feeds it a script that does nothing and requires
it to fail.

**Note on the request.** This was asked for on the basis that Stream-Mapparr already does it.
Measured: Stream-Mapparr's report is not sortable, and `Stream-Mapparr/tests/test_reports_render.py`
actively asserts its report page contains no script element at all. This plugin now deliberately
differs from that sibling.

## v1.26.2141418 (August 2, 2026)

**The emailed report no longer sends a hyperlink that cannot be opened.** Reported by the
operator on the first real delivery: the email arrived with
`/data/channel_mapparr_reports/channel_mapparr_report_20260802_191252.html` rendered as a
clickable link. That path exists only inside the Dispatcharr container, so clicking it from a
mail client does nothing.

The cause was a design decision made in the previous release. The report's path was passed as
the notification's `url` field, on the reasoning that it was a locator rather than a link.
Newsflasharr's email template renders `url` as a hyperlink, so that distinction did not survive
contact with a real mail client.

- No `url` is sent now. Nothing goes in that field unless it is genuinely reachable from an
  inbox.
- The same information is stated as plain text in the notification body instead: the attachment
  filename, then `Kept in /data/channel_mapparr_reports inside the container.` No mail client
  turns that into a link.
- Two tests pin the behaviour, one asserting no `url` is sent and one asserting the body still
  names both the file and its directory. Both were checked by reintroducing the defect and
  confirming they fail.

Nothing else changed. The attachment itself, the report content and the redaction rules are
unaffected.

## v1.26.2141319 (August 2, 2026)

**Reports can now be emailed, using the Newsflasharr plugin as the delivery path.**
Channel Maparr writes its CSV exports to `/data/exports`, and until now there was no way
to get one off the box.

- Three new settings. **Send notifications to Newsflasharr** is the master toggle and is
  **off by default**, because a released plugin must not start writing into another
  plugin's queue the moment it is upgraded. **Email A Report After** chooses between
  `never` and every run that produces an export. **Email Report Format** chooses HTML,
  CSV, or both; the default is HTML alone, so one run sends one email.
- One new action, **Email Report Now**, builds a report from the last processed channels
  and queues it. It refuses, in the persistent red area of the plugin card, when
  Newsflasharr is absent, disabled, missing email settings, missing a routing rule for
  this plugin, or when its collector is not running. It says *queued*, never *sent*:
  `notify()` returning true means durably written to Newsflasharr's queue, not delivered.
- The emailed report is a **new, purpose-built pair of files** in
  `/data/channel_mapparr_reports`, an HTML page and a CSV. The exports in `/data/exports`
  are unchanged and are never emailed.

**The emailed report cannot carry your provider's hostname, by construction.**
Every CSV export opens with a settings header naming the configured M3U sources, which on
a real installation is the provider hostname, and Newsflasharr sends an attachment
verbatim and unredacted.

- `reports.py` builds its model by copying a named allow list of columns out of the rows
  the actions already hold in memory. It never opens an export file, which is pinned by a
  test that walks the module's syntax tree. A column added to a CSV writer later therefore
  cannot start being emailed on its own.
- The settings header is replaced by a fixed safe subset: plugin version, generation time
  in UTC, dry run state, match sensitivity, the country databases actually resolved on
  disk, and row counts.
- Every free text cell is scrubbed of the M3U account names, case insensitively and
  longest match first, and of IPv4 and IPv6 addresses.
- That scrub **fails closed**. If the M3U account lookup raises, no report is built at
  all, rather than one whose redaction was a silent no operation. These names are the
  primary redaction input here, not a backstop.

**Which runs report, and why the list is shorter than it looks.**

- The channel rename preview reports. The category organization preview reports. A
  completed M3U import reports.
- **Organize by Category reports only in Dry Run**, because a real run of it writes no
  export at all. This is stated in the setting's help text rather than left to surprise.
- **The M3U import dry run does not report**, so one import produces one report rather
  than two.
- An audit of the syntax tree pins this list, so a fourth export writer added later cannot
  quietly skip its report.

**Size handling is a fixed row cap, not a trimming loop.** An M3U import can carry
seventeen thousand rows, and three of the paths that build a report run inside the web
request, where a pure Python loop performs no input or output and so never yields. Under
the server's async model that would freeze the whole worker. The cap is applied once, and
both renderings carry a visible line saying how many rows of how many are shown and naming
the complete file.

**The category organization export is now written atomically**, through a temporary file
and a rename, like the other two export writers already were. A plain write left a
truncated file at the final path when it failed part way, with no temporary file to clean
up, and that truncated file was the one an operator would later believe was complete.

**Validate Settings reports emailed-report problems**, using the warning glyph so the
lines actually reach the operator: an unrecognised stored value in either new select, a
Newsflasharr configuration that could not deliver, and a failing M3U account lookup.

**Newsflasharr must be configured on its own settings page for any of this to arrive.**
A routing rule keyed on source `channel-mapparr` and event `usage_report`, sending to
email. Without it the queue write succeeds and the mail is delivered somewhere else and
without its attachment. **Do not** set Newsflasharr's report-absence expectation for this
plugin: that detector measures cadence, and this plugin has no schedule.

**Repository hygiene, done in the same change.** Plugin export files at the repository
root were untracked but not ignored, and each carried the provider hostname; the ignore
rules were widened and the files removed. `.publish-audit.json` was added and every one of
its deny rules was proved to fire against a planted test file. Developer machine paths
were removed from the tracked notes.

## v1.26.2071908 (July 26, 2026)

**Validate Settings reports only what needs acting on.** It previously returned its
entire readout, so every failure parked a wall of mostly-OK lines permanently under the
settings form (Dispatcharr renders `error` persistently on the plugin card and `message`
as a transient toast).

- A failure now returns the failing lines and nothing else, in `error`. No `DB OK`, no
  `Dry Run: ON`, no OK lines at all.
- A clean run returns a short toast and leaves nothing behind:
  `All settings validated successfully.` If an exclusion is configured it adds what that
  exclusion actually resolved to, since confirming that is the reason it is reported here.
- Warnings are not failures, so they ride in the success toast rather than creating a
  persistent card.
- Severity is read from the glyph each report line is built with, now named by
  `_VALIDATION_ERROR_GLYPH` / `_VALIDATION_WARNING_GLYPH`, and a mismatch between a
  counter and its lines is logged rather than silently mis-reported.

**Removed the plugin's self-update check.** `Plugin.fields` is read on Dispatcharr's
per-request hot path, and it made a live call to GitHub's releases API (plus a `/data`
cache write) every time the settings page was rendered. Plugin settings therefore could
not display without outbound network access, and a slow or unreachable GitHub stalled the
request.

- Removed the check itself, the three helpers (`_get_latest_version`,
  `_should_check_for_updates`, `_save_version_check`), the `VERSION_CHECK_FILE` constant
  and its `/data` cache, and both `urllib` imports from `plugin.py`.
- The **Plugin Version** field stays, and now simply reports `Installed: vX.Y.Z`. Operators
  still see what is installed; the plugin no longer has an opinion about what is newest.
- `tests/test_plugin_contract.py::test_no_update_check_remains` fails the build if any of
  that machinery returns to `plugin.py`.
- Unrelated but worth knowing: `logo_matcher.py` still uses the network for the tv-logos
  file list. That is expected, and it runs inside an action rather than on the request path.

## v1.26.2071409 (July 26, 2026)

**New setting: "Channel Groups to Ignore"** - process every group except the ones you name.
Requested by a user running Teamarr, which owns its own static channel group.

- Comma-separated, supports `*` and `?` wildcards, case-insensitive. Composes with
  "Channel Groups to Process" (include first, then subtract), so leaving that blank and
  ignoring one group gives "everything except that group".
- **Enforced everywhere it has to be**, not just where it was easy: the five channel-fetch
  sites, the two actions that replay a persisted results file without fetching channels
  (Rename Channels, Tag Unknown Channels, and the dry-run preview - a stale results file
  produced before the exclusion was set is still filtered, not just a live query), and the
  two write directions that could otherwise create channels *into* an ignored group
  (Organize by Category's target groups, and Import M3U Streams' destination, which now
  refuses the whole run rather than skip the one target). That asymmetry (Organize skips and
  continues, Import refuses the run) is deliberate: Organize is one write per category target,
  Import is one run per destination group.
- **Does not apply to Import M3U Streams' stream matching or duplicate detection.** Those
  read channel names in ignored groups to decide what already exists, but never write to
  them, so the exclusion has nothing to guard there.
- **Fail-closed on a typo.** An entry matching no group refuses the run rather than
  degrading to "process everything" - silent damage to the channels you were protecting is
  the failure this setting exists to prevent. A stray comma reads as blank, not as an
  unmatched entry. Validate Settings reports the resolved exclusion.
- **Organize by Category now also organizes channels that are in no group.** Previously they
  were silently skipped by the same `if group_ids:` gap that bug-044 fixed for the logo
  actions in the prior release. This is a real behaviour change for other installs; on this
  box it is inert (0 of 1440 channels are currently ungrouped).

**Divergence from EPG-Janitor, deliberately:** EPG-Janitor raises when both its group filters
are set, though its help text says the ignore list is applied after the include filter.
Channel-Maparr implements the help text as written. See the spec's follow-ups.

## v1.26.2071035 (July 26, 2026)

**Hardening release. No new settings.** Fixes three defects found while designing the
`ignore_groups` feature (`docs/superpowers/specs/2026-07-26-ignore-groups-design.md`).

- **bug-044 — a typo in "Channel Groups to Process" applied logos to EVERY channel.**
  `_get_all_channels` guarded with `if group_ids:`, so an empty set was indistinguishable
  from `None` and both meant "no filter". The two logo actions built their include set with
  no error path, so an unresolvable value silently widened the scope from the named groups to
  the whole database. Fixed in two layers: an empty set now filters to nothing (loudly), and
  both logo actions refuse an unresolvable include filter with a visible error.
- **Ungrouped channels are no longer at risk of being evicted** when a scope is explicit.
  Channels with no channel group were included only because a blank filter passed `None`.
- **Every failure is now visible.** Dispatcharr's plugin card renders `error` (persistent
  red) and `message` (a transient green toast) but never `status`, and this plugin set
  `error` on none of its ~30 failure returns — so every failure looked like success. An AST
  guard now enforces it.

## v1.26.1930617 (2026-07-12)

Vendor-sync of the shared matcher core (`matching_core.py`) with the **bug-105** zero-width Unicode strip landed in the workspace source.

### Matching (core)

- **Invisible Unicode format characters are now stripped from names before matching.** Some IPTV providers pad names with category-`Cf` characters (ZERO WIDTH SPACE `U+200B`, the zero-width joiners, WORD JOINER `U+2060`, BOM `U+FEFF`, SOFT HYPHEN, bidi marks), typically wrapped around a decorative block glyph, so a name that renders as `UK | BBC 1` actually carries several invisible characters. `\s` does not match them and the decorative-symbol pass does not cover them, so they survived the entire `normalize_name` pipeline and silently destroyed the match rate for that provider's names. They are now removed (not replaced with a space, since they are zero-width, so a ZWSP inside a word does not split it) at the top of `normalize_name`.
- **No behavior change for names without these characters.** The matcher golden baseline is unchanged, since the test corpus contains no `Cf` characters. The vendored core stays byte-identical to the workspace canonical source (sha256 `aa5c8c647e19…`), keeping the parity + hash-pin gates green.

## v1.26.1801833 (2026-06-29)

Vendor-sync of the shared matcher core (`matching_core.py`) with the **bug-098** callsign-rescue hardening landed in the workspace source. **Behavior is unchanged for Channel-Maparr** — it overrides `_compute_callsign_with_confidence` (its `channel_lookup` rescue is already gated to parenthesized positions), so the core method is shadowed and never runs here. This keeps the vendored core byte-identical to the workspace source (parity gate) and is pure future-proofing should that override ever be dropped.

### Matching (core)

- **Denylisted common-word callsign rescue is now gated.** In the shared core, `FuzzyMatcherCore._compute_callsign_with_confidence` no longer rescues a denylisted word (KING/WHO/WOLF/WAVE/WOOD/WEEK...) at end-of-name, and rescues it at the loose path only in OTA branding context (immediately followed by a channel number — new `_OTA_NUMBER_CONTEXT`). Branded `KING 5` / `WAVE 3` / `WOOD TV8` / `WHO 13` are preserved; bare program words like `King of the Hill` / `Doctor Who` extract no callsign. Parenthesized positions keep the full rescue.

### Tooling / CI

- **Core re-pinned.** `scripts/core_manifest.json` updated to the new `matching_core.py` SHA-256; parity + golden gates green (golden baseline unchanged). PR #13 merged to `main`; not released/tagged.

## v1.26.1791324 (2026-06-28)

Matcher shared-core migration. `fuzzy_matcher.py` now **subclasses a single shared, vendored matcher core** — `FuzzyMatcherCore`, defined in the workspace `_shared/matching_core.py` and vendored byte-identically into the plugin folder as `matching_core.py`. This ends the era of a copy-pasted, drifting `fuzzy_matcher.py`: matcher fixes now go to the shared core (edit `_shared/matching_core.py`, re-vendor with `sync_core.py`, regenerate the golden baseline if behavior changed), instead of being hand-ported to four separate copies. The earlier hand-port guide `docs/MATCHER-NORMALIZATION-PORT.md` is now superseded. PR merged; not yet released/tagged.

### Matching

- **`FuzzyMatcher` subclasses `FuzzyMatcherCore`** — Channel-Maparr is a **partial** subclass: it keeps its own `normalize_name`, its `channel_lookup`-rescue callsign ladder, its single-digit token-overlap guard, and its lazy-load `__init__` (no eager 42K-channel load in the constructor), inheriting only the body-compatible primitives from the core.
- **`strip_bare_region` opt-in (core)** — the shared core gained an opt-in bare-region (time-zone word) strip via a `_STRIP_BARE_REGION` class attribute (default off; Channel-Maparr does not opt in).
- **`calculate_similarity` `>= min_ratio` gate (core)** — the core's `calculate_similarity` now uses a Python `>= min_ratio` early-exit gate, replacing the rapidfuzz `score_cutoff` path.

### Tooling / CI

- **Hash-pinned vendored core** — `matching_core.py` is pinned by `scripts/core_manifest.json` (SHA-256) and guarded by a parity gate plus a golden gate in CI; `.gitattributes` keeps it LF.

## (2026-06-25)

Second matcher-normalization batch ported from Lineuparr (PR #13), plus a `calculate_similarity` reconciliation and two unrelated matcher fixes that also landed on main. Purely additive/behavioral-fix work in `fuzzy_matcher.py`: noisy provider stream names with non-Latin scripts and box-bar bouquet tags now normalize to the same form as clean channel-database names, and the similarity backend agrees with the other three matcher copies. See `docs/MATCHER-NORMALIZATION-PORT.md`.

### Matching

- **Non-ASCII preservation in `process_string_for_matching`** — NFKD-fold then keep any `char.isalnum()`, replacing the old ASCII-only `a-z0-9` filter. Previously a name written entirely in Cyrillic / CJK / Arabic was erased to `''`, which then matched everything at 100% (false positives). Non-Latin scripts now survive normalization and compare on their own characters.
- **Leading box-bar bouquet-tag strip (`normalize_name`)** — `_LEADING_BAR_TAG_RE` removes a leading `┃…┃` provider/bouquet tag, so `┃CANAL+┃ NPO 1` → `NPO 1` instead of failing to match `NPO 1`.
- **Box-bar delimiters** — `┃` (U+2503) and `│` (U+2502) added to `GEOGRAPHIC_PATTERNS` and `PROVIDER_PREFIX_PATTERNS`, covering both a single bar after a country/provider code and matched bar pairs.
- **`calculate_similarity` reconciled (bug-026)** — now computes `1 - distance/max(len)` via rapidfuzz `Levenshtein.normalized_similarity` (fast path) with a matching pure-Python max-len fallback, replacing the previous `fuzz.ratio` (Indel) fast path + sum-len pure-Python fallback whose two code paths disagreed. This brings Channel-Maparr in line with the other three `fuzzy_matcher.py` copies.
- **3-letter callsign anchoring in parentheses (bug-062)** — anchors 3-letter callsigns appearing in parentheses (ported from the shared matcher work).
- **Bare-timezone over-strip fix (bug-066)** — ported from Stream-Mapparr; stops over-stripping a bare timezone token.

### Tests

- Full local suite: **195 passing** (up from 184).

## v1.26.1701952 (2026-06-20)

GitHub release: https://github.com/PiratesIRC/Dispatcharr-Channel-Maparr-Plugin/releases/tag/1.26.1701952

Restores OTA (over-the-air) broadcast matching, which had been silently inert, and makes the rendered network label correct. The per-country `*_channels.json` databases carry only premium `National`/`Regional` entries — no `broadcast` type, no `callsign` field — so `broadcast_channels` was always empty, `ota_attempted` stayed 0, and every local-affiliate stream fell through to premium fuzzy matching. Reported by two users (both `ota_attempted: 0`): a 267-channel "US: ABC" group renamed only 25, with 217 affiliates (`ABC 5 (WEWS) CLEVELAND HD`, `ABC 7 (KGO) SAN FRANCISCO HD`, …) reporting "No match found". Validated live across the four major US network groups — **ABC 167, CBS 213, FOX 200, NBC 513 renames** — with the rendered network verified correct on every one.

### Fixed

- **OTA callsign matching restored** — ships `networks.json` (1,915-station US FCC table: `callsign → network_affiliation / community_served_city / community_served_state`) and loads it into `broadcast_channels` + `channel_lookup` whenever the US database is selected. The existing OTA pipeline (`match_broadcast_channel` → `Plugin._format_ota_name`) now renders the configured `OTA Name Format` (default `{NETWORK} - {STATE} {CITY} ({CALLSIGN})`): `ABC 5 (WEWS) CLEVELAND HD → ABC - OH Cleveland (WEWS)`, `FOX (KTVU) → FOX - CA Oakland (KTVU)`. Previously-generic premium matches (`US: ABC (WXYZ) → ABC`) now resolve to the specific station (`ABC - MI Detroit (WXYZ)`).
- **Honor the stream's stated network** — `Plugin._extract_stream_network` reads the network a stream names (`US: CBS 7 (WBBJ-DT3) …`) and `_format_ota_name` prefers it over the FCC station's primary affiliation, which disagrees for subchannels and network-owned independents. `CBS 7 (WBBJ-DT3) JACKSON HD → CBS - TN Jackson (WBBJ)` (instead of ABC, WBBJ's main affiliation). On US: CBS this cut wrong/malformed network labels from **23 → 0**.
- **Hardened `_parse_network_affiliation`** — the fallback when a stream states no network now handles the messy real FCC strings: case-insensitive subchannel markers (`CBS Ch 3.1`), multi-network joins (`CBS & FOX`, `CBS. FOX, CW`, `ABC,CBS,CW`), callsign-prefixed (`KALB/NBC → NBC`), and parenthetical annotations (`ABC (main) CBS (multicast) → ABC`).
- **Parenthesized-callsign override** — a callsign in parentheses is an explicit signal, so `_compute_callsign_with_confidence` Priority 1 now accepts a denylisted English word there *if it is a real loaded station*: `KING` (Seattle NBC), `WOOD` (Grand Rapids NBC), `WAVE` (Louisville NBC). The callsign denylist exists to stop Priority 4 mis-reading prose (`King of the Hill → KING`); the gate is `callsign in self.channel_lookup`, so non-station words stay rejected (`HBO (WEST)`, `Disney (KIDS)`) and **unparenthesized** matches keep the strict denylist. Recovered +10 OTA renames on US: NBC.

### Data

- **`networks.json`** — US FCC station table (callsign → network/city/state, 1,915 stations), ported from Stream-Mapparr. US-only; absent for non-US deployments (loader degrades gracefully, OTA simply disabled).

### Tests

- `tests/test_broadcast_ota.py` (station-table loading + callsign→station resolution) and `tests/test_ota_network.py` (affiliation parsing, stream-network extraction, parenthesized-override + regression guards). Full suite: **184 passing**.

## v1.26.1651015 (2026-06-14)

GitHub release: https://github.com/PiratesIRC/Dispatcharr-Channel-Maparr-Plugin/releases/tag/1.26.1651015
Dispatcharr/Plugins PR: https://github.com/Dispatcharr/Plugins/pull/128

Matcher hardening, channel-data cleanup, and a manifest fix. Ports three `normalize_name` input-cleaning fixes from Stream-Mapparr (the matcher template) so noisy provider stream names normalize to the same form as clean channel-database names — purely additive to `fuzzy_matcher.py` (122 insertions, 0 deletions; no existing matching logic changed). Also deduplicates the channel databases, adds Norwegian support, and corrects two corrupted `plugin.json` button labels. See `docs/MATCHER-NORMALIZATION-PORT.md`.

### Matching

- **Stylized-Unicode decoration stripping (bug-048)** — Drops whole tokens that are pure stylized decoration (superscript / small-capital tier markers, bullets) before the ASCII tag pipeline, detected by Unicode character *name* rather than code-point range. A superscript "RAW" suffix no longer blocks a match to `WeatherNation`. Real ASCII tier words (Gold/VIP) and non-Latin scripts (Arabic/Cyrillic/CJK) are preserved.
- **Emoji-as-letter normalization (bug-051)** — Maps an emoji used as a letter inside a word (`SP⚽RTS` → `SPoRTS`, the beIN family) to its letter when flanked by ASCII letters, and strips emoji used purely as decoration plus zero-width selectors. `beIN SP⚽RTS` now matches `beIN Sports`.
- **Numeric resolution markers (bug-055)** — Strips `720p` / `1080p` / `2160p` / `3840P`-style markers (a 3–4 digit run glued to p/i) that the keyword quality list misses, while keeping bare numbers (`Channel 4`, `Studio 1080`), 5-digit runs, and spaced standalone roman numerals (`Volume 100 I`) intact.

Beneficial side effect: the NFKD canonicalization in the stylized-strip step unifies accented and ASCII spellings of the same channel, so `UniMás`/`UniMas` and `TeleFórmula`/`TeleFormula` now match where they previously did not. Verified: 0 changes to any ASCII channel name across all 42,246 database names; no different-channel false-merges.

### Data

- **Deduplicated channel databases** — removed 651 fully-identical rows across 7 country files (UK 168, MX 206, DE 136, CA 62, BR 43, FR 19, ES 17); all `*_channels.json` normalized to LF.
- **Norwegian channel database (`NO_channels.json`)** — 94 channels; registered `NO → norway` in `COUNTRY_DIR_MAP` so the per-channel logo action resolves them. Coverage is now **12 countries**.

### Fixed

- **plugin.json button labels** — `Apply Per-Channel Logos` and `Show Status` showed a literal `?` instead of the ❖ / ⓘ icons (the earlier BMP-icon fix patched `plugin.py` but `plugin.json` drifted; the running plugin was unaffected since it uses the class labels). Now match `plugin.py` exactly (U+2756 / U+24D8).

### Tests

- `tests/test_normalization_port.py` (48 cases) locks the three matcher fixes at the helper, regex, and full-pipeline levels, with editor-proof escaped Unicode constants, plus a CI-enforced corpus no-regression gate (0 ASCII-name changes across ~41.5K names). `test_plugin_contract.py` gains exact `button_label` parity (plugin.json ↔ Plugin.actions) and a no-`?`-placeholder guard. Full suite: **151 passing**.

## v1.26.1430910 (2026-05-23)

GitHub release: https://github.com/PiratesIRC/Dispatcharr-Channel-Maparr-Plugin/releases/tag/1.26.1430910
Dispatcharr/Plugins PR: https://github.com/Dispatcharr/Plugins/pull/95

Feature release ported from Lineuparr. Adds an alias-driven Stage 0 to the matching pipeline, per-channel logos from the tv-logo/tv-logos GitHub repo, a persistent progress file with a Show Status button, and full help text on every settings field.

### Hotfixes folded into this release

- **Per-channel logos used the wrong GitHub API** (would have silently truncated to 1000 logos per country). Switched to the Git Trees API with `recursive=1` so `united-states` and other large directories return complete results. 403 rate-limit errors now surface a distinct user-facing message instead of generic "failed".
- **Progress file path was unwritable** by the uwsgi `dispatch` user (plugin dir is `root:root` mode 755). Moved to `/data/channel_mapparr_progress.json`, matching the convention other Dispatcharr plugins use. Write failures now log at WARNING (log-once) instead of silently swallowed at DEBUG.
- **Astral-plane emoji button labels** (🎨, 📊) were silently rejected by Dispatcharr's plugin loader (surrogate-pair validator). Swapped to BMP symbols (`❖`, `ⓘ`).
- **Alias lookup was inverted**: original implementation assumed query=channel, but Channel-Maparr's pipeline calls `fuzzy_match(stream, channel_candidates)`. Built a reverse alias index (`normalized_variant → canonical_channel`) so stream-side queries hit the alias map.
- **CSV "Match Type: None" was a literal string** for unmatched rows, reading like a bug. Now writes empty string.
- **Multi-token country prefixes** like `CA FR:` only stripped half (leaving `"CA"` stranded). Extended geographic prefix regex to handle two-token prefixes.
- **User-reported `RDS / TVA Sports / TSN` mismatches**: The CA database stores bare RDS as `Réseau des Sports (RDS) HD`, but the `(RDS)` parenthetical is stripped during normalization, leaving only `"Réseau des Sports"` — unreachable from streams named `RDS`. Added 13 Canadian aliases (`Réseau des Sports (RDS) HD` ← `RDS`, `RDS HD`, `RDS 1`, `RDS 1 HD`; `RDS2 HD` ← `RDS 2`; `TVA Sports`; `TSN 1-5 HD` ← `TSN n RAW`/`TSN n BK`). User's full failing case set now passes 14/14.

### New

- **Channel-alias Stage 0 (`aliases.py`, 205 entries)** — Curated `channel_name → [variants]` map runs before the fuzzy stages. An O(1) exact-or-near-exact alias hit short-circuits fuzzy scoring, so "FOX News Channel" finds streams named "FNC" or "Fox News" instantly and reliably. Users can add their own via `FuzzyMatcher.set_user_aliases()`.
- **Per-channel logos (`apply_tv_logos` action + `logo_matcher.py`)** — Fuzzy-matches each channel without a logo to the [tv-logo/tv-logos](https://github.com/tv-logo/tv-logos) repo, creates Logo records pointing at the raw GitHub URLs, and assigns them in bulk. Iterates the country codes from `channel_databases`. The existing single-default-logo action is preserved as **Apply Default Logo**.
- **Show Status action + persistent progress (`progress_status.py`)** — `ProgressTracker` now persists state to `.channel_maparr_progress.json` next to the plugin. Click **📊 Show Status** to see live percent + ETA without watching container logs. Surfaces stale-run warnings if updates stop for >2 min.
- **`help_text` on every settings field** — All 15 settings now ship with a one-sentence explanation of what they do and when to change them.

### Tooling

- `set_user_aliases()` on `FuzzyMatcher` lets callers merge custom aliases on top of the builtin set without rebuilding the matcher.

## v1.26.1430845 (2026-05-23)

Matching-accuracy release. Six improvements ported from Lineuparr's recent rework. Together: ~12-point accuracy gain on a curated 46-case harness (baseline 88% → 100%) with no regressions in true positives. Returns `None` instead of a wrong sibling/zone variant when the database lacks a precise match — a quiet miss is better than a confident wrong answer.

### Matching accuracy (fuzzy_matcher.py)

- **Callsign denylist** — 50-word frozenset blocks K/W-shape English words (WITH, WATCH, WWE, KING, KIDS, WORLD, …) from extracting as US broadcast callsigns. Eliminates false positives like "Bizarre Foods *with* Andrew Zimmern" → callsign "WITH".
- **Callsign confidence + cache** — `extract_callsign` now returns `(callsign, is_high_confidence)`. Parenthesized/end-of-name extractions are high-confidence; loose mid-name matches are low-confidence. Cached in `_callsign_cache` per channel name. Foundation for asymmetric callsign anchoring (used by future stages).
- **CamelCase + number-word + dot normalization** — `JusticeCentral.TV` → `Justice Central TV`, `DangerTV` → `Danger TV`, `BBC Three` → `BBC 3`. 4-char floor on the acronym split protects `MeTV`/`truTV`.
- **East/West parenthetical promotion** — `(W)`/`(E)`/`(West)`/`(East)` are converted to bare `West`/`East` words *before* parenthetical stripping, so zoned lineup entries can survive normalization with their zone intact.
- **Token-overlap guard in exact stage** — The 97%+ same-string branch now requires majority token overlap, catching `ABC News` vs `BBC News` (93% similar, only `news` shared).
- **Smarter `_has_token_overlap` (majority mode)** — Now demotes `network`/`channel`/`television` to common (they're brand suffixes, not distinguishing). Adds three guards: subset (one side is subset and larger has a distinctive >=5-char token), divergent (both sides have unique >=4-char tokens), numeric (both sides have unique numeric/ordinal tokens). Catches sibling-channel false positives like `Sky Cinema Disney` vs `Sky Cinema Decades` and `BBC One` vs `BBC Two`.
- **Always-majority fuzzy stage + trailing-number guard** — `_trailing_number` rejects `Foo 1` vs `Foo 2` (`HBO 1` vs `HBO 2`, `ESPN 1` vs `ESPN 2`). All matching stages always require majority overlap, not the previous score-dependent toggle.
- **Inside-loop guards** — Stage 2 substring and stage 3 fuzzy now apply the overlap/threshold guards *inside* the per-candidate loop. Previously, a high-scoring but guard-rejected candidate suppressed lower-scoring valid candidates — fixed.

### Tooling

- **Test harness (`.wolf/test_matching.py`)** — 46-case standalone harness loads the matcher against real US/UK/CA databases and exercises true positives, true negatives, exact-expected matches, expected-none cases, and callsign extraction. Not shipped with the plugin.

## v1.26.1001200 (2026-04-10)

Performance and reliability release. All items from docs/TODO.md completed. M3U import matching reduced from 32 hours to 6 seconds (19K streams against 31K channels).

### Performance

- **Token-based candidate pre-filter** — Inverted index (`build_token_index()` / `get_candidates()`) maps normalized tokens to channel names. Fuzzy matching now searches ~50-200 candidates instead of 31K. Applied to all 4 fuzzy match code paths: process_channels, organize dry run, organize live, and M3U import. Benchmark: 19,200x speedup on M3U import matching (32 hours -> 6 seconds).
- **Early termination in Levenshtein** — `calculate_similarity()` now accepts a `min_ratio` parameter. Length-difference pre-check skips impossible matches instantly; row-level early termination aborts the DP matrix when min distance is already exceeded. `find_best_match()` uses dynamic `min_ratio` (raises cutoff as better scores are found).
- **`rapidfuzz` integration** — Conditional import chain: `rapidfuzz` (10-100x faster C extension) -> `thefuzz` -> built-in Levenshtein. `score_cutoff` optimization used only with `rapidfuzz` (not supported by `thefuzz`).
- **Django query optimizations** — Removed unnecessary `select_related` on `.values()` queries. Added `.only()` to stream fetches to limit selected columns. Prefetched all Stream objects before import loop to eliminate N+1 `Stream.objects.get()` queries.

### Reliability

- **Atomic CSV writes** — Both `preview_changes_action()` and `_export_m3u_import_preview()` now write to a temp file and atomically rename via `os.replace()`. Orphan temp files are cleaned up on exception.
- **Background threading for Organize by Category** — Added `"background": True` to the organize action to prevent uwsgi worker timeout kills on long-running category matching.

### Bugfixes

- **`thefuzz` compatibility** — `thefuzz.fuzz.ratio()` does not support the `score_cutoff` parameter (rapidfuzz-only). Added `_HAS_SCORE_CUTOFF` flag to avoid `TypeError` when only `thefuzz` is installed.
- **Stream query fix** — Removed non-existent `group_title` field from `.only()` queries which caused `FieldDoesNotExist` at runtime. The Stream model uses `channel_group` (FK) not `group_title`.
- **Prefetch safety** — `stream_objects[stream_id]` replaced with `.get()` + skip/log to handle streams deleted between prefetch and import loop.

### New Features

- **`match_all_streams()` method** — Returns all matches above threshold sorted by score (exact -> substring -> fuzzy pipeline). Useful for CSV preview exports showing top N alternatives per channel.

### Distribution

- Published to GitHub: [v1.26.1001200](https://github.com/PiratesIRC/Dispatcharr-Channel-Maparr-Plugin/releases/tag/1.26.1001200)
- Submitted to official Dispatcharr Plugin Repository: [Dispatcharr/Plugins#31](https://github.com/Dispatcharr/Plugins/pull/31)
- Added plugin repo metadata to `plugin.json`: `license`, `repo_url`, `discord_thread`, `min_dispatcharr_version`
- Removed legacy files from repo: `channels.json`, `channels.txt`, `networks.json`
- Updated README with current features, settings, performance docs, and troubleshooting

---

## v1.26.1000740 (2026-04-10)

Major optimization release porting proven patterns from Lineuparr. Requires Dispatcharr v0.20.0+.

### Performance

- **Normalization caching** — `precompute_normalizations()` pre-computes and caches normalized forms for all candidate names before matching loops. Avoids redundant re-normalization on every query. Three cache layers: `_norm_cache`, `_norm_nospace_cache`, `_processed_cache`.
- **False-positive guards** — Length-scaled thresholds (95% for short names <=4 chars, 90% for medium <=8) and token overlap checks prevent false matches like "ACC"/"AMC" or "abc news"/"fox news".
- **Provider prefix stripping** — `PROVIDER_PREFIX_PATTERNS` automatically strip IPTV prefixes (`US:`, `USA|`, `(FR)`, etc.) from stream names before matching.
- **East/West preservation** — Regional variants (HBO East, HBO West) are no longer merged during normalization. They are treated as distinct channels.

### New Features

- **Background threading** — M3U import runs in a daemon thread to avoid HTTP timeouts. Includes `_try_start_thread()` locking and `_stop_event` for graceful cancellation via the UI.
- **ProgressTracker** — Replaces ad-hoc progress logging with a dedicated class. Sends WebSocket updates with percentage and ETA to the Dispatcharr UI. Adaptive update intervals (3s for small jobs, 10s for large).
- **SmartRateLimiter** — Configurable delay between database writes during large imports (None/Low/Medium/High).
- **Dynamic M3U source dropdown** — The M3U Source field is now a select dropdown populated from `M3UAccount` objects in the database, replacing the old manual text input.
- **Match sensitivity dropdown** — Replaced the numeric threshold (0-100) with a select dropdown matching Lineuparr's pattern: Relaxed (70), Normal (80), Strict (90), Exact (95). Legacy numeric settings are still supported as fallback.

### Architecture

- **PluginConfig class** — All configuration constants extracted from the Plugin class into a dedicated `PluginConfig` class for cleaner organization.
- **Improved `run()` method** — Logs action start/end, sends WebSocket notifications for completed non-background actions, handles the `background` flag for threaded operations.
- **`stop()` method** — Called by Dispatcharr when the user requests cancellation. Sets `_stop_event` which is checked in all long-running loops (channel processing, stream matching, M3U import).

### Plugin Settings (GUI)

All settings are rendered in the Dispatcharr plugin card UI. Settings persist across plugin updates automatically via Dispatcharr's `PluginConfig` model.

| Setting | Type | Default | Description |
|---------|------|---------|-------------|
| Channel Databases | string | `US` | Comma-separated country codes (AU, BR, CA, DE, ES, FR, IN, MX, NL, UK, US) |
| Match Sensitivity | select | `normal` | Relaxed (70), Normal (80), Strict (90), Exact (95) |
| Channel Groups to Process | string | *(empty)* | Limit rename/logo actions to specific groups |
| Category Organization Groups | string | *(empty)* | Source groups for category-based reorganization |
| M3U Source | select | `All sources` | Filter streams to a specific M3U account |
| M3U Group Filter | string | *(empty)* | Pre-match filter by M3U group-title |
| Category Filter | string | *(empty)* | Post-match filter by database category |
| Custom Import Group Name | string | *(empty)* | Override category-based group naming |
| OTA Name Format | string | `{NETWORK} - {STATE} {CITY} ({CALLSIGN})` | Format template for broadcast channel names |
| Unknown Channel Suffix | string | ` [Unk]` | Appended to unmatched channels |
| Ignored Tags | string | `[4K], [FHD], [HD], [SD], [Unknown], [Unk], [Slow], [Dead]` | Tags stripped before matching |
| Default Logo | string | *(empty)* | Logo display name from Dispatcharr's Logos page |
| Dry Run Mode | boolean | `false` | Preview changes without modifying anything |
| Rate Limiting | select | `None` | Delay between DB writes (None/Low/Medium/High) |

### Action Buttons

| Action | Color | Description |
|--------|-------|-------------|
| Validate Settings | blue/outline | Check DB connectivity, databases, and settings |
| Load & Process Channels | green/filled | Scan groups and determine standardized names |
| Rename Channels | green/filled | Apply names (or CSV preview in Dry Run) |
| Tag Unknown Channels | green/filled | Append suffix to unmatched channels |
| Apply Logos | green/filled | Assign default logo to channels without one |
| Organize by Category | green/filled | Move channels into category groups (or CSV preview) |
| Import M3U Streams | violet/filled | Background import from M3U (or CSV preview) |
| Clear CSV Exports | red/outline | Delete all plugin CSV files |

### Version Format

Changed from semantic versioning (`0.7.0a`) to timestamp format (`Major.YY.DDDHHMM`) matching the Lineuparr convention. Example: `1.26.1000740` = major 1, year 2026, day 100 (Apr 10), 07:40.

---

## v0.7.0 (2025)

- Migrated from HTTP API pattern to Django ORM (see `docs/MIGRATION_GUIDE.md`)
- Removed credential fields (`dispatcharr_url`, username, password)
- Added WebSocket notifications via `send_websocket_update()`
- Added M3U stream import with category-based organization

## v0.6.0a (2025)

- Initial release with HTTP API pattern
- OTA broadcast and premium/cable channel matching
- 11 country channel databases
