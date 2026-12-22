#pragma once
#include <stdint.h>
#include <stddef.h>
// SR064 host transport envelope, not a replacement Symbian graphics protocol.
// Only fixed-width integers cross Win64/Win32. Never publish native pointers.
enum { SR064_MAGIC=0x34365253, SR064_PROTOCOL=1,
 SR064_CONTROL_BYTES=4096, SR064_RING_BYTES=16*1024*1024,
 SR064_DATA_BYTES=48*1024*1024, SR064_TOTAL_BYTES=SR064_CONTROL_BYTES+SR064_DATA_BYTES,
 SR064_SET_REG=1, SR064_EXECUTE=2, SR064_ACK=3, SR064_STOP=4 };
struct SR064BridgeControl {
 uint32_t magic,version,bytes;
 volatile long request,acknowledged;
 uint32_t command,argument;
 volatile long life,fault,completion;
 uint32_t transaction;
 volatile long regs[14];
};
#ifdef __cplusplus
#define SR064_ASSERT static_assert
#else
#define SR064_ASSERT _Static_assert
#endif
SR064_ASSERT(sizeof(long)==4,"Windows LONG wire must remain32");
SR064_ASSERT(offsetof(struct SR064BridgeControl,regs)==44,"fixed cross-bitness layout");
SR064_ASSERT(sizeof(struct SR064BridgeControl)==100,"no native pointers/padding on wire");
