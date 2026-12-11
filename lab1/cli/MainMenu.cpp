#include "MainMenu.h"

#include "BigIntMenu.h"
#include "Menu.h"
#include "SetMenu.h"

namespace lab1::cli {

void runMainMenu(std::istream& in, std::ostream& out) {
  const std::vector<MenuItem> items = {
      {"Длинное целое со знаком (BigInt)", [&] { runBigIntMenu(in, out); }},
      {"Неориентированное канторовское множество (CantorSet)", [&] { runSetMenu(in, out); }},
  };
  runMenu(in, out, "Лабораторная работа №1", items);
}

}  // namespace lab1::cli
