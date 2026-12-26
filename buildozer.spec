
[app]

title = TikTok Booster
package.name = tiktokbooster
package.domain = com.ossa2005

source.dir = .
source.include_exts = py,json,png,jpg,kv

version = 1.0

requirements = python3,kivy

orientation = portrait
fullscreen = 0

android.api = 34
android.minapi = 26
android.ndk = 27b
android.ndk_api = 26
android.archs = arm64-v8a
android.accept_sdk_license = True

p4a.branch = develop

[buildozer]

log_level = 2
warn_on_root = 1
