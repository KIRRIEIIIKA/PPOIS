#include <catch2/catch_test_macros.hpp>
#include <sstream>

#include "BigIntMenu.h"
#include "MainMenu.h"
#include "Menu.h"
#include "SetMenu.h"

using namespace lab1::cli;

namespace {

template <typename Menu>
std::string run(Menu menu, const std::string& input) {
  std::istringstream in(input);
  std::ostringstream out;
  menu(in, out);
  return out.str();
}

bool contains(const std::string& text, const std::string& part) {
  return text.find(part) != std::string::npos;
}

}  // namespace

TEST_CASE("Menu invalid choice and end of input") {
  const std::string output = run(runBigIntMenu, "99\nabc\n3x\n");
  CHECK(contains(output, "Неверный пункт меню"));
}

TEST_CASE("Menu promptLine with closed input") {
  std::istringstream in("");
  std::ostringstream out;
  CHECK_THROWS(promptLine(in, out, "? "));
}

TEST_CASE("BigIntMenu arithmetic on A and B") {
  const std::string head = "1\n123456789012345678901234567890\n2\n1000\n";
  CHECK(contains(run(runBigIntMenu, head + "3\n0\n"), "A = 123456789012345678901234567890, B = 1000"));
  CHECK(contains(run(runBigIntMenu, head + "4\n0\n"), "123456789012345678901234568890"));
  CHECK(contains(run(runBigIntMenu, head + "8\n0\n"), "123456789012345678901234566890"));
  CHECK(contains(run(runBigIntMenu, head + "12\n0\n"), "123456789012345678901234567890000"));
  CHECK(contains(run(runBigIntMenu, head + "16\n0\n"), "123456789012345678901234567"));
}

TEST_CASE("BigIntMenu integer operands and compound assignment") {
  const std::string head = "1\n100\n2\n7\n";
  CHECK(contains(run(runBigIntMenu, head + "5\n5\n0\n"), "результат = 105"));
  CHECK(contains(run(runBigIntMenu, head + "6\n0\n"), "A = 107"));
  CHECK(contains(run(runBigIntMenu, head + "7\n3\n0\n"), "A = 103"));
  CHECK(contains(run(runBigIntMenu, head + "19\n3\n0\n"), "A = 33"));
}

TEST_CASE("BigIntMenu increments comparison and conversion") {
  const std::string head = "1\n5\n2\n7\n";
  CHECK(contains(run(runBigIntMenu, head + "20\n0\n"), "++A = 6"));
  CHECK(contains(run(runBigIntMenu, head + "21\n0\n"), "A++ вернуло = 5"));
  CHECK(contains(run(runBigIntMenu, head + "22\n0\n"), "--A = 4"));
  CHECK(contains(run(runBigIntMenu, head + "23\n0\n"), "A теперь = 4"));
  CHECK(contains(run(runBigIntMenu, head + "24\n0\n"), "A < ?: да"));
  CHECK(contains(run(runBigIntMenu, head + "25\n5\n0\n"), "A == ?: да"));
  CHECK(contains(run(runBigIntMenu, head + "26\n0\n"), "long long: 5"));
}

TEST_CASE("BigIntMenu user errors do not stop the program") {
  CHECK(contains(run(runBigIntMenu, "16\n0\n"), "Деление на ноль"));
  CHECK(contains(run(runBigIntMenu, "1\nxyz\n0\n"), "Неверный формат"));
  CHECK(contains(run(runBigIntMenu, "17\n99999999999999999999\n0\n"), "не помещается"));
  CHECK(contains(run(runBigIntMenu, "1\n"), "Ошибка"));
}

TEST_CASE("SetMenu input size and membership") {
  const std::string head = "1\n{a, b, {a, b}}\n2\n{b, c}\n";
  CHECK(contains(run(runSetMenu, head + "3\n0\n"), "A = {a, b, {a, b}}\nB = {b, c}"));
  CHECK(contains(run(runSetMenu, head + "4\n0\n"), "нет"));
  CHECK(contains(run(runSetMenu, head + "5\n0\n"), "|A| = 3"));
  CHECK(contains(run(runSetMenu, head + "8\n{b, a}\n0\n"), "да"));
}

TEST_CASE("SetMenu add and remove elements") {
  const std::string head = "1\n{a}\n";
  CHECK(contains(run(runSetMenu, head + "6\nb\n0\n"), "добавлен\nA = {a, b}"));
  CHECK(contains(run(runSetMenu, head + "6\na\n0\n"), "уже был в A"));
  CHECK(contains(run(runSetMenu, head + "7\na\n0\n"), "удалён\nA = {}"));
  CHECK(contains(run(runSetMenu, head + "7\nz\n0\n"), "в A не было"));
}

TEST_CASE("SetMenu set operations power set and comparison") {
  const std::string head = "1\n{a, b}\n2\n{b, c}\n";
  CHECK(contains(run(runSetMenu, head + "9\n0\n"), "результат = {a, b, c}"));
  CHECK(contains(run(runSetMenu, head + "10\n0\n"), "A = {a, b, c}"));
  CHECK(contains(run(runSetMenu, head + "11\n0\n"), "результат = {b}"));
  CHECK(contains(run(runSetMenu, head + "12\n0\n"), "A = {b}"));
  CHECK(contains(run(runSetMenu, head + "13\n0\n"), "результат = {a}"));
  CHECK(contains(run(runSetMenu, head + "14\n0\n"), "A = {a}"));
  CHECK(contains(run(runSetMenu, head + "15\n0\n"), "P(A) = {{}, {a}, {b}, {a, b}}"));
  CHECK(contains(run(runSetMenu, head + "16\n0\n"), "не равны"));
  CHECK(contains(run(runSetMenu, "16\n0\n"), "равны"));
}

TEST_CASE("SetMenu user errors") {
  CHECK(contains(run(runSetMenu, "1\n{a\n0\n"), "Ошибка разбора"));
}

TEST_CASE("MainMenu submenus") {
  CHECK(contains(run(runMainMenu, "1\n0\n0\n"), "=== Длинное целое ==="));
  CHECK(contains(run(runMainMenu, "2\n0\n0\n"), "=== Канторовское множество ==="));
}
