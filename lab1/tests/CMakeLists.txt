include(FetchContent)
FetchContent_Declare(
  Catch2
  URL https://github.com/catchorg/Catch2/archive/refs/tags/v3.5.2.zip
)
FetchContent_MakeAvailable(Catch2)
list(APPEND CMAKE_MODULE_PATH ${catch2_SOURCE_DIR}/extras)
include(Catch)

file(GLOB TEST_SOURCES CONFIGURE_DEPENDS *.cpp)
add_executable(lab1_tests ${TEST_SOURCES})
target_link_libraries(lab1_tests PRIVATE lab1_core lab1_options Catch2::Catch2WithMain)
if(TARGET lab1_cli)
  target_link_libraries(lab1_tests PRIVATE lab1_cli)
endif()
catch_discover_tests(lab1_tests)
