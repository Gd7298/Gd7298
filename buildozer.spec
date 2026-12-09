[app]
title = AI Photo Studio
package.name = aiphoto
package.domain = org.gurudev
source.dir = .
source.include_exts = py,png,jpg,jpeg,kv,json
version = 1.0.0
requirements = python3,kivy,requests,plyer
p4a.branch = develop
orientation = portrait
fullscreen = 0
android.permissions = INTERNET,READ_MEDIA_IMAGES,READ_EXTERNAL_STORAGE
android.api = 35
android.minapi = 24
android.ndk = 28c
android.archs = arm64-v8a
android.skip_update = False
android.accept_sdk_license = True

[buildozer]
log_level = 2
warn_on_root = 1
