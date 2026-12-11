<img src="assets/betterpipe-icon.png" alt="BetterPipe icon: a phone with a red play button" width="128" style="image-rendering: pixelated">

# BetterPipe

[![Downloads](https://img.shields.io/github/downloads/SpiritEXEWasTaken/BetterPipe/total?label=downloads&color=2185A6)](https://github.com/SpiritEXEWasTaken/BetterPipe/releases)
[![Stars](https://img.shields.io/github/stars/SpiritEXEWasTaken/BetterPipe?color=BA1839)](https://github.com/SpiritEXEWasTaken/BetterPipe/stargazers)
[![Latest release](https://img.shields.io/github/v/release/SpiritEXEWasTaken/BetterPipe?label=release)](https://github.com/SpiritEXEWasTaken/BetterPipe/releases/latest)
[![License: GPLv3](https://img.shields.io/github/license/SpiritEXEWasTaken/BetterPipe)](LICENSE)

![Platform](https://img.shields.io/badge/platform-Android%20phone%20and%20tablet-3DDC84?logo=android&logoColor=white)
![AI-assisted](https://img.shields.io/badge/AI--assisted-Codebuff-blue)
![Last commit](https://img.shields.io/github/last-commit/SpiritEXEWasTaken/BetterPipe)

> [!WARNING]
> **AI-assisted.** This project was written with an AI coding assistant and only lightly reviewed by a human. It is an app you install on a phone that streams video from the internet, so read the code and test it before you install it.

**Play these videos on a phone or a tablet.** BetterPipe is the phone version of [PipeVR](https://github.com/SpiritEXEWasTaken/PipeVR). It keeps everything PipeVR does, without the VR mode.

> **On a VR headset, use [PipeVR](https://github.com/SpiritEXEWasTaken/PipeVR) instead.** It has the same features plus the VR mode, the theater, the surroundings and head tracking.

## What it does

- **Sites:** YouTube, Twitch, Kick, Patreon, Floatplane, Rumble, Odysee, Dailymotion, Vimeo, Nebula, BiliBili and NicoNico. "Search all sites" searches all of them at once.
- **YouTube account:** TV-style code sign-in, with several accounts. Home, Subscriptions, History, Watch later, Liked and playlists. Watch history and resume sync with your other devices. Likes and dislikes, subscribing, comments and replies (including liking them), age-restricted and members-only videos.
- **Shorts mode:** looping Shorts with likes, dislikes and comments. YouTube feeds leave Shorts out, since they have their own mode.
- **360° videos:** 360° and VR180 videos play in the normal player. Turn on the 360° button and drag the picture to look around.
- **Live chat:** 15 minutes of history, a pop-out chat window, and sending on Twitch and Kick.
- **Captions:** YouTube's styled captions (positions, colors, fonts, effects). Captions also work on Vimeo, Dailymotion, Nebula, Rumble and BiliBili.
- **The rest of PipePipe:** no ads, SponsorBlock, Return YouTube Dislike, DeArrow, downloads with the built-in downloader, subscriptions and feeds, a small window player, and casting to another BetterPipe device on the same network.

## What is different from PipeVR

- No VR mode: no OpenXR, no headset permissions, no theater or surroundings, and no native code. The app draws the normal phone screens only.
- The APK is smaller, and it installs on any Android phone or tablet (Android 7.0 and newer). It needs no NDK to build.
- Everything else is the same code, so a fix here belongs in PipeVR too, and the other way round.

## Known limitations

These come from the sites themselves, not from bugs in BetterPipe:

- **YouTube live chat can be read but not sent.** BetterPipe signs in to YouTube the way the YouTube TV app does, and YouTube refuses chat messages from that kind of sign-in. Google also blocks signing in to Google inside an app's web page, so there's no other way in. Use the YouTube app or website to chat.
- **YouTube comments can't be deleted from BetterPipe.** The YouTube TV sign-in offers no delete action for comments. Delete them on the website.
- **Following and unfollowing on Twitch happens on Twitch's own page.** Twitch only accepts follow changes from its website, so the Follow button opens the channel's Twitch page inside BetterPipe, already signed in.
- **Paid content needs a membership:** Nebula, Floatplane and members-only Patreon posts. Nebula's free sample videos play without an account.
- **Rumble and Dailymotion** sometimes run a bot check. BetterPipe gets past it with the system's browser engine, so the first video can take a few seconds to start.

## Installing

Download the APK from [Releases](https://github.com/SpiritEXEWasTaken/BetterPipe/releases) and open it on the phone, or install it with `adb install BetterPipe-*.apk`. Android asks you to allow installs from this source the first time.

## Building

You need JDK 25 and the Android SDK (compile SDK 37). You do not need the NDK any more. Set `sdk.dir` in `local.properties`, then run:

```
JAVA_HOME=<JDK 25> ./gradlew assembleDebug
```

- `app/`: the Android app.
- `extractor/`: the site extractors (YouTube, Twitch, Kick, Patreon and the others). The app build includes it automatically.

## Credits

BetterPipe is a fork of [PipeVR](https://github.com/SpiritEXEWasTaken/PipeVR), which is a fork of [PipePipe](https://codeberg.org/NullPointerException/PipePipe), which is based on [NewPipe](https://github.com/TeamNewPipe/NewPipe). BetterPipe keeps the GPLv3 license of all of them.
