BetterPipe version numbers
==========================

Every release has a version number made of three parts: MAJOR.MINOR.PATCH (for example 1.2.0).
BetterPipe starts at 1.0.0, and it has its own numbers: they do not follow PipeVR's numbers.

Which part goes up depends on what the release contains:

  MAJOR  (1.2.0 -> 2.0.0)  A big update: a redesign, a large new area of the app, or a change that
                           works differently from before (for example, settings or data from older
                           versions need converting, or a feature people relied on was removed).

  MINOR  (1.2.0 -> 1.3.0)  New features, with nothing that used to work changing in a way people
                           would notice. Bug fixes can come along too.

  PATCH  (1.2.0 -> 1.2.1)  Bug fixes only. No new features.

When a higher part goes up, the parts after it go back to 0 (1.2.3 -> 1.3.0, 1.3.0 -> 2.0.0).

How to release
--------------

1. In app/build.gradle, set appVersionName to the new number and raise baseVersionCode by 1.
   Android only installs an update when this code is higher than the installed one.
2. Build the release APK, signed with the BetterPipe key:

       ./gradlew assembleRelease

3. On GitHub, publish a release tagged vMAJOR.MINOR.PATCH (for example v1.2.0), titled
   "BetterPipe MAJOR.MINOR.PATCH". Attach the arm64 APK twice:
     - BetterPipe-MAJOR.MINOR.PATCH-arm64.apk (the versioned name)
     - BetterPipe-arm64.apk (the same file, so releases/latest/download/BetterPipe-arm64.apk always
       points at the newest version)

Everyone's BetterPipe checks GitHub for new releases and offers the update with a notification
(Settings > Updates).
