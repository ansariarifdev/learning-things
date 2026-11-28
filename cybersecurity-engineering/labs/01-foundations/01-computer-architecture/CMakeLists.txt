cmake_minimum_required(VERSION 3.20)
project(inspect_layout LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

add_executable(inspect_layout src/inspect_layout.cpp)
target_compile_options(inspect_layout PRIVATE -Wall -Wextra -Wpedantic)

enable_testing()
add_test(
  NAME layout_report
  COMMAND python3 ${CMAKE_CURRENT_SOURCE_DIR}/tests/check_output.py $<TARGET_FILE:inspect_layout>
)
