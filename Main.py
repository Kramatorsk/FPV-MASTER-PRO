
[app]

title = FPV MASTER PRO
package.name = fpvmasterpro
package.domain = com.fpvmaster

source.dir = .
source.include_exts = py,json,png,jpg,kv

version = 4.1.0

requirements = python3,kivy

orientation = portrait
fullscreen = 0

android.archs = arm64-v8a
android.minapi = 23
android.api = 35
android.accept_sdk_license = True

[buildozer]

log_level = 2
warn_on_root = 1
