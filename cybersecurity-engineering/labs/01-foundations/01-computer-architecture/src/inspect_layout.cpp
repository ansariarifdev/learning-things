#include <cstddef>
#include <cstdint>
#include <iostream>
#include <unistd.h>

namespace {

struct Sample {
  char tag;
  int value;
};

constexpr std::uint32_t kPattern = 0x01020304u;

void print_pattern_bytes() {
  const std::uint32_t native = kPattern;
  const auto* native_bytes = reinterpret_cast<const unsigned char*>(&native);
  std::cout << "u32_0x01020304_mem=";
  for (std::size_t i = 0; i < sizeof(native); ++i) {
    if (i != 0) {
      std::cout << ',';
    }
    const int hi = (native_bytes[i] >> 4) & 0xf;
    const int lo = native_bytes[i] & 0xf;
    constexpr char kHex[] = "0123456789abcdef";
    std::cout << kHex[hi] << kHex[lo];
  }
  std::cout << '\n';
}

}  // namespace

int main() {
  const std::uint16_t probe = 0x1;
  const auto* probe_bytes = reinterpret_cast<const unsigned char*>(&probe);
  const char* endian = probe_bytes[0] == 1 ? "little" : "big";

  std::cout << "endian=" << endian << '\n';
  std::cout << "int_bytes=" << sizeof(int) << '\n';
  std::cout << "long_bytes=" << sizeof(long) << '\n';
  std::cout << "pointer_bytes=" << sizeof(void*) << '\n';
  std::cout << "page_size=" << static_cast<long>(sysconf(_SC_PAGESIZE)) << '\n';
  std::cout << "sample_tag_offset=" << offsetof(Sample, tag) << '\n';
  std::cout << "sample_value_offset=" << offsetof(Sample, value) << '\n';
  std::cout << "sample_size=" << sizeof(Sample) << '\n';
  print_pattern_bytes();
  return 0;
}
