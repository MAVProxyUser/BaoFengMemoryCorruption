ENTRY(entry)
SECTIONS {
 . = 0x030e4000;
 .text : { KEEP(*(.entry)) KEEP(*(.text.agent_restore)) *(.text*) *(.rodata*) }
 . = ALIGN(4);
 __image_end = .;
 /DISCARD/ : { *(.comment) *(.note*) *(.eh_frame*) }
 ASSERT(__image_end <= 0x030e8000, "agent crosses the live codec boundary")
}
