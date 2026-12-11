#include "Menu.h"

#include <istream>
#include <ostream>
#include <stdexcept>

namespace lab1::cli {
namespace {

constexpr int kExitChoice = 0;
constexpr int kInvalidChoice = -1;

void printMenu(std::ostream& out, const std::string& title, const std::vector<MenuItem>& items) {
  out << "\n=== " << title << " ===\n";
  for (std::size_t i = 0; i < items.size(); ++i) {
    out << i + 1 << ". " << items[i].title << '\n';
  }
  out << kExitChoice << ". Назад\n> ";
}

int parseChoice(const std::string& line, std::size_t itemCount) {
  try {
    std::size_t parsed = 0;
    const int value = std::stoi(line, &parsed);
    const bool isValid = parsed == line.size() && value >= kExitChoice && static_cast<std::size_t>(value) <= itemCount;
    return isValid ? value : kInvalidChoice;
  } catch (const std::exception&) {
    return kInvalidChoice;
  }
}

void executeSafely(std::ostream& out, const MenuItem& item) {
  try {
    item.action();
  } catch (const std::exception& error) {
    out << "Ошибка: " << error.what() << '\n';
  }
}

}  // namespace

void runMenu(std::istream& in, std::ostream& out, const std::string& title, const std::vector<MenuItem>& items) {
  std::string line;
  while (true) {
    printMenu(out, title, items);
    if (!std::getline(in, line)) {
      return;
    }
    const int choice = parseChoice(line, items.size());
    if (choice == kExitChoice) {
      return;
    }
    if (choice == kInvalidChoice) {
      out << "Неверный пункт меню\n";
      continue;
    }
    executeSafely(out, items[static_cast<std::size_t>(choice) - 1]);
  }
}

std::string promptLine(std::istream& in, std::ostream& out, const std::string& message) {
  out << message;
  std::string line;
  if (!std::getline(in, line)) {
    throw std::runtime_error("Ввод закончился");
  }
  return line;
}

}  // namespace lab1::cli
