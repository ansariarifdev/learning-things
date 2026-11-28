#pragma once

#include <cstddef>
#include <optional>

namespace cse::vm {

// Queries the OS virtual memory page size via sysconf(_SC_PAGESIZE).
// Returns 0 if the OS value is invalid or not a power of two.
std::size_t query_page_size() noexcept;

// Returns true when n is non-zero and a power of two.
constexpr bool is_power_of_two(std::size_t n) noexcept {
  return n != 0 && (n & (n - 1)) == 0;
}

// Broken rounding helper retained to demonstrate unsigned wrap-around when
// size is near SIZE_MAX.
std::size_t broken_round_up_unchecked(std::size_t size,
                                      std::size_t page_size) noexcept;

// Safe page-size rounding that rejects non-power-of-two page sizes and
// integer overflow.
std::optional<std::size_t> checked_round_up(std::size_t size,
                                            std::size_t page_size) noexcept;

// Broken mmap check that only tests for nullptr and misses MAP_FAILED (-1).
bool broken_is_valid_mapping(const void* addr) noexcept;

// Safe mmap return check that rejects both MAP_FAILED and nullptr.
bool is_valid_mapping(const void* addr) noexcept;

// Broken protection helper that assumes 4096-byte pages and ignores mprotect
// errors. Intended only for demonstrating the broken invariant in tests.
bool broken_seal_subpage_4k(void* base_addr) noexcept;

// Enforces PROT_READ on an aligned, non-empty page range and checks the
// kernel return status. Stores errno on failure if out_errno is non-null.
bool seal_readonly(void* addr,
                   std::size_t len,
                   std::size_t page_size,
                   int* out_errno = nullptr) noexcept;

}  // namespace cse::vm
