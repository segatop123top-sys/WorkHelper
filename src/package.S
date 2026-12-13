.section .rdata,"a",@progbits
.balign 16
.globl package_start,package_end
package_start:
.incbin "WorkHelper.lua"
package_end:
