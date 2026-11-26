# Lyrics extensions for Echo

[Echo](https://github.com/brahmkshatriya/echo) extension list with 19 third-party lyrics
providers. Every entry is its own repository with its own release; this repository only
holds the list Echo reads.

## Add the list

In Echo open **Settings → Extensions → Add extension** and paste:

```
https://raw.githubusercontent.com/ram22002/echo-extensions/main/echo_extensions.json
```

Echo fetches `echo_extensions.json`, shows every entry, and installs the `.eapk` from that
extension's latest GitHub release. Removing an entry only removes the list, not the
extensions you installed from it.

## What is in the list

| Extension | Provider | Repository |
| --- | --- | --- |
| `echo_lyrics_applemusic` | Apple Music | [Echo-Lyrics-AppleMusic](https://github.com/ram22002/Echo-Lyrics-AppleMusic) |
| `echo_lyrics_betterlyrics` | BetterLyrics | [Echo-Lyrics-BetterLyrics](https://github.com/ram22002/Echo-Lyrics-BetterLyrics) |
| `echo_lyrics_musixmatch` | Musixmatch | [Echo-Lyrics-Musixmatch](https://github.com/ram22002/Echo-Lyrics-Musixmatch) |
| `echo_lyrics_youtubemusic` | YouTube Music | [Echo-Lyrics-YouTubeMusic](https://github.com/ram22002/Echo-Lyrics-YouTubeMusic) |
| `echo_lyrics_lrclib` | LRCLIB | [Echo-Lyrics-LRCLIB](https://github.com/ram22002/Echo-Lyrics-LRCLIB) |
| `echo_lyrics_qqmusic` | QQ Music | [Echo-Lyrics-QQMusic](https://github.com/ram22002/Echo-Lyrics-QQMusic) |
| `echo_lyrics_netease` | NetEase Cloud Music | [Echo-Lyrics-NetEase](https://github.com/ram22002/Echo-Lyrics-NetEase) |
| `echo_lyrics_kugou` | KuGou Music | [Echo-Lyrics-KuGou](https://github.com/ram22002/Echo-Lyrics-KuGou) |
| `echo_lyrics_soda` | Soda (Luna) | [Echo-Lyrics-Soda](https://github.com/ram22002/Echo-Lyrics-Soda) |
| `echo_lyrics_rmmrevival` | RMM Revival | [Echo-Lyrics-RMMRevival](https://github.com/ram22002/Echo-Lyrics-RMMRevival) |
| `echo_lyrics_petitlyrics` | PetitLyrics | [Echo-Lyrics-PetitLyrics](https://github.com/ram22002/Echo-Lyrics-PetitLyrics) |
| `echo_lyrics_binilyrics` | BiniLyrics | [Echo-Lyrics-BiniLyrics](https://github.com/ram22002/Echo-Lyrics-BiniLyrics) |
| `echo_lyrics_unison` | Unison | [Echo-Lyrics-Unison](https://github.com/ram22002/Echo-Lyrics-Unison) |
| `echo_lyrics_simpmusic` | SimpMusic | [Echo-Lyrics-SimpMusic](https://github.com/ram22002/Echo-Lyrics-SimpMusic) |
| `echo_lyrics_amll` | AMLL | [Echo-Lyrics-AMLL](https://github.com/ram22002/Echo-Lyrics-AMLL) |
| `echo_lyrics_lunabeat` | LunaBeat | [Echo-Lyrics-LunaBeat](https://github.com/ram22002/Echo-Lyrics-LunaBeat) |
| `echo_lyrics_lyricify` | Lyricify | [Echo-Lyrics-Lyricify](https://github.com/ram22002/Echo-Lyrics-Lyricify) |
| `echo_lyrics_genius` | Genius | [Echo-Lyrics-Genius](https://github.com/ram22002/Echo-Lyrics-Genius) |
| `echo_lyrics_lrcred` | lrc.red | [Echo-Lyrics-LrcRed](https://github.com/ram22002/Echo-Lyrics-LrcRed) |

## Formats

An entry uses Echo's own keys:

```json
{
  "id": "echo_lyrics_lrclib",
  "type": "lyrics",
  "name": "LRCLIB",
  "subtitle": "Synced and plain lyrics from LRCLIB, the open lyrics database.",
  "iconUrl": "https://lrclib.net/favicon.ico",
  "url": "https://lrclib.net",
  "updateUrl": "https://api.github.com/repos/ram22002/Echo-Lyrics-LRCLIB/releases/latest"
}
```

`id`, `name` and `updateUrl` are required. `subtitle`, `iconUrl` and the extra `type` /
`url` fields are optional display metadata; Echo ignores keys it does not use.
`updateUrl` has to be a GitHub repository URL — Echo appends `/releases/latest` and installs
the asset whose name ends with `apk` (the `.eapk` files here).

## Status of the providers

Some upstream APIs cannot be used without credentials or a licensed client, and a few
change their signature requirements. Each repository's README documents what was verified
and what is not usable keyless; nothing here fakes data or bypasses authentication.

## Notes

Providers are not affiliated with this list. Lyrics belong to their respective services and
rightsholders; each extension is used subject to that service's terms.
