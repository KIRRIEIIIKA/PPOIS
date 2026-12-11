#include <iostream>

#ifdef _WIN32
#include <windows.h>
#endif

#include "MainMenu.h"

int main() {
#ifdef _WIN32
  SetConsoleOutputCP(CP_UTF8);
  SetConsoleCP(CP_UTF8);
#endif
  lab1::cli::runMainMenu(std::cin, std::cout);
  return 0;
}
