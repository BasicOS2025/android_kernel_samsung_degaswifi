# Linux 4.19 Degaswifi port material

This directory contains the source patch, kernel configuration, and the available Git bundle for the experimental SM-T230/PXA1088 port.

The complete kernel source tree is not included. The git-bundle/goyawifi-kernel.bundle file has head de9b726ad50c337ace95547262b12449e83b4e04 but requires upstream prerequisite commit fff6a2c04d4d8d19cb189ecb8eef61d17c5cfac8. Fetch that base from https://github.com/samsung-goya/android_kernel_samsung_goyawifi before applying or verifying the bundle. The exact patch is in patches/t110-lineage24-to-pxa1088-degaswifi.patch.

The patch/config are source materials. The r01 experimental artifacts are also included in `artifacts/`:

- `kernel-zImage-dtb-degaswifi-r01` - Linux 4.19 zImage plus the r01 Degaswifi DTB tail.
- `boot.img` - staged Samsung legacy boot image containing the r01 kernel, source ROM ramdisk, and DTB tail.
- `build_t230_boot.py` - reproducible boot-image assembly script.

These are not hardware-boot-tested. Use only for analysis or local staging.
