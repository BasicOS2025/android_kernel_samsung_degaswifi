# degaswifi kernel materials (SM-T230)

This repository contains experimental Linux 4.19 port materials: a patch set, kernel configuration, and a Git bundle based on the LineageOS 24 goyawifi/T110 kernel tree. The bundle requires an upstream prerequisite commit that is not included here. This is not a complete kernel source tree.

The device tree currently uses the separately published prebuilt Linux 3.17 kernel artifact. That binary is not rebuildable from this repository. The 4.19 port was built as a kernel image, but it has not been tested on an SM-T230 and is not a validated replacement `boot.img`.
