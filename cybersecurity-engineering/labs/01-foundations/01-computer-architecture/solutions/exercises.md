# Exercise notes

These notes are for after you have written a prediction.

## Exercise 1

If `int value` is placed before `char tag`, `value` occupies offset 0 and has size 4. `tag` can sit at offset 4. The struct's alignment follows the strictest member, which is 4, so the compiler adds three bytes of tail padding. `sizeof` is 8. `offsetof(value)` is 0 and `offsetof(tag)` is 4.

## Exercise 2

For `char`, `double`, `char` on an ABI where `double` is 8-byte aligned, expect the first `char` at 0, seven padding bytes, the `double` at 8, the second `char` at 16, and seven bytes of tail padding. `sizeof` is 24. Confirm with `offsetof` before treating this paragraph as true for a different ABI.

## Exercise 3

300 is `0x012c`. Big-endian on the wire is the two bytes `01 2c` if you store a 16-bit value, or `00 00 01 2c` for a 32-bit value. Write those bytes explicitly. Do not write a host `uint32_t` and hope the file matches.

```cpp
unsigned char out[4] = {0x00, 0x00, 0x01, 0x2c};
```
