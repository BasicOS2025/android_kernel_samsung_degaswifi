from pathlib import Path

root = Path("/root/kernel-goyawifi-4.19")

p = root / "arch/arm/mach-mmp/Kconfig"
s = p.read_text()
s = s.replace("Marvell PXA168/910/MMP2/PXA988", "Marvell PXA168/910/MMP2/PXA988/PXA1088", 1)
marker = "\nendmenu\n\nconfig CPU_PXA168"
block = """
config MACH_PXA1088_DT
    bool "Support Marvell PXA1088 (Cortex-A7) platforms from device tree"
    depends on ARCH_MULTI_V7
    select ARM_GIC
    select PINCTRL
    select PINCTRL_SINGLE
    select COMMON_CLK
    help
      Include the initial Device Tree machine entry for the Marvell PXA1088
      based Samsung Galaxy Tab 3 Lite Wi-Fi (SM-T230). This is kept separate
      from PXA988 because its Cortex-A7 SMP, power, clock and reset support
      requires a dedicated port.

"""
assert marker in s and "config MACH_PXA1088_DT" not in s
s = s.replace(marker, "\n" + block + "endmenu\n\nconfig CPU_PXA168", 1)
p.write_text(s)

p = root / "arch/arm/mach-mmp/Makefile"
s = p.read_text()
needle = "obj-$(CONFIG_MACH_PXA988_DT)\t+= pxa988-dt.o"
assert s.count(needle) == 1 and "pxa1088-dt.o" not in s
p.write_text(s.replace(needle, needle + "\nobj-$(CONFIG_MACH_PXA1088_DT)\t+= pxa1088-dt.o", 1))

p = root / "arch/arm/mach-mmp/pxa988-dt.c"
s = p.read_text()
marker = "/*\n * Initial DT-only entry for the PXA1088 Degas Wi-Fi board.\n"
assert s.count(marker) == 1
p.write_text(s.split(marker, 1)[0].rstrip() + "\n")

p = root / "arch/arm/mach-mmp/pxa1088-dt.c"
assert not p.exists()
p.write_text("""// SPDX-License-Identifier: GPL-2.0
/*
 * Initial Marvell PXA1088 Device Tree machine entry.
 *
 * This deliberately does not reuse the PXA988 Cortex-A9 power/SMP setup.
 * PXA1088 native Cortex-A7 SMP, clocks, reset and power management still
 * need to be ported before this is suitable for device boot testing.
 */

#include <linux/init.h>
#include <linux/irqchip.h>
#include <asm/mach/arch.h>

#include "common.h"

static void __init pxa1088_dt_init_irq(void)
{
    irqchip_init();
}

static const char *const pxa1088_dt_board_compat[] __initconst = {
    "mrvl,pxa1088-sec",
    "mrvl,pxa1088",
    NULL,
};

DT_MACHINE_START(PXA1088_DT, "Marvell PXA1088 (Device Tree)")
    .map_io        = mmp_map_io,
    .init_irq      = pxa1088_dt_init_irq,
    .dt_compat     = pxa1088_dt_board_compat,
MACHINE_END
""")

p = root / "arch/arm/configs/degaswifi_android_defconfig"
s = p.read_text()
assert s.count("CONFIG_MACH_PXA988_DT=y") == 1
p.write_text(s.replace("CONFIG_MACH_PXA988_DT=y", "CONFIG_MACH_PXA1088_DT=y", 1))
print("Separated the PXA1088 machine entry and defconfig from PXA988 PM/SMP.")

