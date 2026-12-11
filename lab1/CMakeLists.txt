cmake_minimum_required(VERSION 3.16)
project(lab1 LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

option(ENABLE_COVERAGE "Собирать с измерением покрытия (gcc/clang)" OFF)
option(WARNINGS_AS_ERRORS "Считать предупреждения ошибками" OFF)
option(BUILD_TESTING "Собирать unit-тесты" ON)

# Общие флаги для всех наших целей (не для сторонних библиотек).
add_library(lab1_options INTERFACE)
if(MSVC)
  target_compile_options(lab1_options INTERFACE /W4 /utf-8)
  if(WARNINGS_AS_ERRORS)
    target_compile_options(lab1_options INTERFACE /WX)
  endif()
else()
  target_compile_options(lab1_options INTERFACE -Wall -Wextra -Wpedantic)
  if(WARNINGS_AS_ERRORS)
    target_compile_options(lab1_options INTERFACE -Werror)
  endif()
endif()
if(ENABLE_COVERAGE AND NOT MSVC)
  target_compile_options(lab1_options INTERFACE --coverage -O0 -g)
  target_link_options(lab1_options INTERFACE --coverage)
endif()

# Предметная область: BigInt и CantorSet (без какого-либо ввода-вывода меню).
file(GLOB CORE_SOURCES CONFIGURE_DEPENDS src/*.cpp)
add_library(lab1_core STATIC ${CORE_SOURCES})
target_include_directories(lab1_core PUBLIC include)
target_link_libraries(lab1_core PUBLIC lab1_options)

# Консольный интерфейс: зависит от предметной области, но не наоборот.
file(GLOB CLI_SOURCES CONFIGURE_DEPENDS cli/*.cpp)
if(CLI_SOURCES)
  add_library(lab1_cli STATIC ${CLI_SOURCES})
  target_include_directories(lab1_cli PUBLIC cli)
  target_link_libraries(lab1_cli PUBLIC lab1_core)

  add_executable(lab1 app/main.cpp)
  target_link_libraries(lab1 PRIVATE lab1_cli)
  install(TARGETS lab1 RUNTIME DESTINATION .)
endif()

if(BUILD_TESTING)
  enable_testing()
  add_subdirectory(tests)
endif()
