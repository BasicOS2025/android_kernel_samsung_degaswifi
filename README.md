# degaswifi kernel materials (SM-T230)

This repository contains experimental Linux 4.19 port materials: a patch set, kernel configuration, and a Git bundle based on the LineageOS 24 goyawifi/T110 kernel tree. The bundle requires an upstream prerequisite commit that is not included here. This is not a complete kernel source tree.

The device tree currently uses the separately published prebuilt Linux 3.17 kernel artifact. That binary is not rebuildable from this repository. The experimental Linux 4.19 r01 kernel, staged `boot.img`, and assembly script are stored under `source-4.19/artifacts/`. They have not been tested on an SM-T230 and are not validated replacement boot images.
