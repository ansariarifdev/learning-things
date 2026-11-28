cmake_minimum_required(VERSION 3.20)
project(net_inspect LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

add_library(net_core
  src/packet_parser.cpp
  src/route_table.cpp
  src/tcp_fsm.cpp
)
target_include_directories(net_core PUBLIC ${CMAKE_CURRENT_SOURCE_DIR}/src)
target_compile_options(net_core PRIVATE -Wall -Wextra -Wpedantic)

add_executable(net_inspect src/net_inspect.cpp)
target_link_libraries(net_inspect PRIVATE net_core)
target_compile_options(net_inspect PRIVATE -Wall -Wextra -Wpedantic)

add_executable(unit_tests tests/unit_tests.cpp)
target_link_libraries(unit_tests PRIVATE net_core)
target_compile_options(unit_tests PRIVATE -Wall -Wextra -Wpedantic)

enable_testing()
add_test(NAME unit_tests COMMAND unit_tests)
add_test(
  NAME integration_check
  COMMAND python3 ${CMAKE_CURRENT_SOURCE_DIR}/tests/check_output.py $<TARGET_FILE:net_inspect> $<TARGET_FILE:unit_tests>
)
