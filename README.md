# Lyrics Extensions for Echo Compose

<p align="center">
  A collection of third-party lyrics extensions for <b>Echo Compose</b> (multiplatform Wasm/WASI <code>.ewasm</code>), powered by <a href="https://github.com/brahmkshatriya/echo"><b>Echo</b></a>.
</p>

<p align="center">
  <a href="https://github.com/ram22002/echo-extensions/actions"><img src="https://img.shields.io/github/actions/workflow/status/ram22002/echo-extensions/validate.yml?branch=main&label=Validate" alt="Validate"></a>
  <a href="https://github.com/brahmkshatriya/echo"><img src="https://img.shields.io/badge/Echo-Compose%20Wasm-blue" alt="Echo Compose Extension"></a>
</p>

---

## 📥 Installation

In **Echo Compose**, open **Settings → Extensions → Add extension** and paste:

```text
https://raw.githubusercontent.com/ram22002/echo-extensions/main/echo_extensions.json
```

Echo fetches `echo_extensions.json`, lists every provider, and installs the `.ewasm` package from each extension's latest GitHub release.

---

## 🎤 Included Providers

| Provider | Sync / Format | Repository |
|---|---|---|
| **LRCLIB** | Word-synced / Synced / Plain | [Echo-Lyrics-LRCLIB](https://github.com/ram22002/Echo-Lyrics-LRCLIB) |
| **NetEase Cloud Music** | Word-synced (YRC) / Synced / Plain | [Echo-Lyrics-NetEase](https://github.com/ram22002/Echo-Lyrics-NetEase) |
| **KuGou Music** | Word-synced (KRC) / Synced / Plain | [Echo-Lyrics-KuGou](https://github.com/ram22002/Echo-Lyrics-KuGou) |
| **BetterLyrics** | Word-synced (TTML) / Plain | [Echo-Lyrics-BetterLyrics](https://github.com/ram22002/Echo-Lyrics-BetterLyrics) |
| **BiniLyrics** | Word-synced (TTML) / Plain | [Echo-Lyrics-BiniLyrics](https://github.com/ram22002/Echo-Lyrics-BiniLyrics) |
| **AMLL** | Word-synced (TTML) / Plain | [Echo-Lyrics-AMLL](https://github.com/ram22002/Echo-Lyrics-AMLL) |
| **LunaBeat** | Word-synced (TTML) / Plain | [Echo-Lyrics-LunaBeat](https://github.com/ram22002/Echo-Lyrics-LunaBeat) |
| **RMM Revival** | Word-synced (TTML) / Plain | [Echo-Lyrics-RMMRevival](https://github.com/ram22002/Echo-Lyrics-RMMRevival) |
| **lrc.red** | Word-synced (TTML) / Plain | [Echo-Lyrics-LrcRed](https://github.com/ram22002/Echo-Lyrics-LrcRed) |
| **Genius** | Plain | [Echo-Lyrics-Genius](https://github.com/ram22002/Echo-Lyrics-Genius) |

---

## 🙏 Credits & Acknowledgments

- **[Echo](https://github.com/brahmkshatriya/echo)** by [Brahmkshatriya](https://github.com/brahmkshatriya)
- Providers are not affiliated with this list; usage is subject to each upstream service's terms.
