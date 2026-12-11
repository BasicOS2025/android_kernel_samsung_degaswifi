# SM-T230 / PXA1088 Linux 4.19 experimental kernel build

Built 2026-12-09 from the LineageOS 24 T110/goyawifi Linux 4.19 source tree, adapted for PXA1088 / SM-T230.

- Source: `samsung-goya/android_kernel_samsung_goyawifi`
- Base commit: `de9b726ad50c337ace95547262b12449e83b4e04`
- Working branch: `codex/pxa1088-degaswifi-port`

## Build result

`make -j32 ARCH=arm CROSS_COMPILE=arm-linux-gnueabi- zImage dtbs` completed successfully. The configuration has `CONFIG_SMP=y`, `CONFIG_NR_CPUS=4`, and `CONFIG_ARM_ARCH_TIMER=y`. All six Degaswifi DTBs contain four Cortex-A7 CPU nodes with the `marvell,pxa1088-smp` enable method.

The PXA1088 machine setup now enables the ARM architected timer and the PXA1x88 watchdog clock, configures both APBC timer clocks, initializes the 4.19 PXA988-compatible clock provider with its six MMIO regions, and resets the three SDH controllers. Each SDHCI node has the required `io` and `core` clock references so the eMMC host can acquire its clocks.

## Included files

- `kernel-zImage`, six standalone board DTBs, and three zImages with the matching non-USA Degaswifi DTB appended
- `.config`, `System.map`, and `vmlinux`
- `source-port.patch` and SHA-256 checksums

## Appended-DTB variants

The `kernel-zImage-dtb-degaswifi-r01`, `-r02`, and `-r03` files are the kernel zImage followed by that board revision's DTB. The build has `CONFIG_ARM_APPENDED_DTB=y`. The r01/r02 DTBs describe 1 GiB of RAM; r03 describes 1.5 GiB. Use the variant matching the tablet's board revision and memory layout. These are kernel images, not Android `boot.img` files; they do not include a ramdisk or boot header.

## Status and limitation

This is an experimental kernel build, not a boot-tested ROM or a flash-ready `boot.img`. No SM-T230 device was available for boot testing. SMP online bring-up was added, but CPU hotplug power-down and suspend/resume are not fully ported or verified. Do not describe this image as bootable until it has been tested on hardware.

## Staged r01 artifacts

`artifacts/boot.img` is the staged legacy Samsung boot image for the r01 Degaswifi kernel/DTB. `artifacts/kernel-zImage-dtb-degaswifi-r01` is the kernel-plus-DTB artifact used to assemble it. `artifacts/build_t230_boot.py` reproduces the staged image structure, including the legacy boot-image SHA-1 field.
