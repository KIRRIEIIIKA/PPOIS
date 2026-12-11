#include "BigIntMenu.h"

#include <array>
#include <istream>
#include <ostream>

#include "Menu.h"
#include "lab1/BigInt.h"

namespace lab1::cli {
namespace {

struct Operation {
  const char* symbol;
  BigInt (*binary)(const BigInt&, const BigInt&);
  void (*compound)(BigInt&, const BigInt&);
};

struct Comparison {
  const char* symbol;
  bool (*test)(const BigInt&, const BigInt&);
};

const std::array<Operation, 4> kOperations = {{
    {"+", [](const BigInt& l, const BigInt& r) { return l + r; }, [](BigInt& l, const BigInt& r) { l += r; }},
    {"-", [](const BigInt& l, const BigInt& r) { return l - r; }, [](BigInt& l, const BigInt& r) { l -= r; }},
    {"*", [](const BigInt& l, const BigInt& r) { return l * r; }, [](BigInt& l, const BigInt& r) { l *= r; }},
    {"/", [](const BigInt& l, const BigInt& r) { return l / r; }, [](BigInt& l, const BigInt& r) { l /= r; }},
}};

const std::array<Comparison, 6> kComparisons = {{
    {"==", [](const BigInt& l, const BigInt& r) { return l == r; }},
    {"!=", [](const BigInt& l, const BigInt& r) { return l != r; }},
    {"<", [](const BigInt& l, const BigInt& r) { return l < r; }},
    {"<=", [](const BigInt& l, const BigInt& r) { return l <= r; }},
    {">", [](const BigInt& l, const BigInt& r) { return l > r; }},
    {">=", [](const BigInt& l, const BigInt& r) { return l >= r; }},
}};

class BigIntSession {
 public:
  BigIntSession(std::istream& in, std::ostream& out) : in_(in), out_(out) {}

  void run() { runMenu(in_, out_, "Длинное целое", buildItems()); }

 private:
  std::vector<MenuItem> buildItems() {
    std::vector<MenuItem> items = {
        {"Ввести A", [this] { a_ = BigInt(promptLine(in_, out_, "A = ")); }},
        {"Ввести B", [this] { b_ = BigInt(promptLine(in_, out_, "B = ")); }},
        {"Показать A и B", [this] { out_ << "A = " << a_ << ", B = " << b_ << '\n'; }},
    };
    addArithmeticItems(items);
    addIncrementItems(items);
    addComparisonItems(items);
    return items;
  }

  void addArithmeticItems(std::vector<MenuItem>& items) {
    for (const Operation& op : kOperations) {
      const std::string symbol = op.symbol;
      items.push_back({"A " + symbol + " B", [this, &op] { show("результат", op.binary(a_, b_)); }});
      items.push_back({"A " + symbol + " n (обычное целое)", [this, &op] { show("результат", op.binary(a_, readInteger())); }});
      items.push_back({"A " + symbol + "= B", [this, &op] { op.compound(a_, b_); show("A", a_); }});
      items.push_back({"A " + symbol + "= n (обычное целое)", [this, &op] { op.compound(a_, readInteger()); show("A", a_); }});
    }
  }

  void addIncrementItems(std::vector<MenuItem>& items) {
    items.push_back({"++A", [this] { show("++A", ++a_); }});
    items.push_back({"A++", [this] { show("A++ вернуло", a_++); show("A теперь", a_); }});
    items.push_back({"--A", [this] { show("--A", --a_); }});
    items.push_back({"A--", [this] { show("A-- вернуло", a_--); show("A теперь", a_); }});
  }

  void addComparisonItems(std::vector<MenuItem>& items) {
    items.push_back({"Сравнить A и B", [this] { compare(b_); }});
    items.push_back({"Сравнить A с обычным целым", [this] { compare(readInteger()); }});
    items.push_back({"Привести A к long long", [this] { out_ << "long long: " << static_cast<long long>(a_) << '\n'; }});
  }

  BigInt readInteger() {
    const std::string text = promptLine(in_, out_, "n = ");
    return BigInt(static_cast<long long>(BigInt(text)));  // проверяет, что n помещается в long long
  }

  void show(const std::string& label, const BigInt& value) { out_ << label << " = " << value << '\n'; }

  void compare(const BigInt& other) {
    for (const Comparison& comparison : kComparisons) {
      out_ << "A " << comparison.symbol << " ?: " << (comparison.test(a_, other) ? "да" : "нет") << '\n';
    }
  }

  std::istream& in_;
  std::ostream& out_;
  BigInt a_;
  BigInt b_;
};

}  // namespace

void runBigIntMenu(std::istream& in, std::ostream& out) {
  BigIntSession(in, out).run();
}

}  // namespace lab1::cli
