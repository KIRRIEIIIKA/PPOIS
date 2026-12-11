#include "SetMenu.h"

#include <array>
#include <istream>
#include <ostream>

#include "Menu.h"
#include "lab1/CantorSet.h"

namespace lab1::cli {
namespace {

struct Operation {
  const char* name;
  const char* symbol;
  CantorSet (*binary)(const CantorSet&, const CantorSet&);
  void (*compound)(CantorSet&, const CantorSet&);
};

const std::array<Operation, 3> kOperations = {{
    {"объединение", "+", [](const CantorSet& l, const CantorSet& r) { return l + r; }, [](CantorSet& l, const CantorSet& r) { l += r; }},
    {"пересечение", "*", [](const CantorSet& l, const CantorSet& r) { return l * r; }, [](CantorSet& l, const CantorSet& r) { l *= r; }},
    {"разность", "-", [](const CantorSet& l, const CantorSet& r) { return l - r; }, [](CantorSet& l, const CantorSet& r) { l -= r; }},
}};
class SetSession {
 public:
  SetSession(std::istream& in, std::ostream& out) : in_(in), out_(out) {}

  void run() { runMenu(in_, out_, "Канторовское множество", buildItems()); }

 private:
  std::vector<MenuItem> buildItems() {
    std::vector<MenuItem> items = {
        {"Ввести A, например {a, b, {a, b}, {}}", [this] { a_ = CantorSet::fromString(promptLine(in_, out_, "A = ")); }},
        {"Ввести B", [this] { b_ = CantorSet::fromString(promptLine(in_, out_, "B = ")); }},
        {"Показать A и B", [this] { out_ << "A = " << a_ << "\nB = " << b_ << '\n'; }},
    };
    addElementItems(items);
    addOperationItems(items);
    items.push_back({"Булеан A", [this] { out_ << "P(A) = " << a_.powerSet() << '\n'; }});
    items.push_back({"A == B ?", [this] { out_ << (a_ == b_ ? "равны" : "не равны") << '\n'; }});
    return items;
  }

  void addElementItems(std::vector<MenuItem>& items) {
    items.push_back({"A пусто?", [this] { out_ << (a_.isEmpty() ? "да" : "нет") << '\n'; }});
    items.push_back({"Мощность A", [this] { out_ << "|A| = " << a_.size() << '\n'; }});
    items.push_back({"Добавить элемент в A", [this] {
                       out_ << (a_.add(readElement()) ? "добавлен" : "уже был в A") << "\nA = " << a_ << '\n';
                     }});
    items.push_back({"Удалить элемент из A", [this] {
                       out_ << (a_.remove(readElement()) ? "удалён" : "в A не было") << "\nA = " << a_ << '\n';
                     }});
    items.push_back({"Принадлежит ли элемент A (A[x])", [this] { out_ << (a_[readElement()] ? "да" : "нет") << '\n'; }});
  }

  void addOperationItems(std::vector<MenuItem>& items) {
    for (const Operation& op : kOperations) {
      const std::string symbol = op.symbol;
      items.push_back({std::string("A ") + symbol + " B (" + op.name + ")",
                       [this, &op] { out_ << "результат = " << op.binary(a_, b_) << '\n'; }});
      items.push_back({"A " + symbol + "= B", [this, &op] { op.compound(a_, b_); out_ << "A = " << a_ << '\n'; }});
    }
  }

  Element readElement() { return CantorSet::parseElement(promptLine(in_, out_, "Элемент (a или {a, b}): ")); }

  std::istream& in_;
  std::ostream& out_;
  CantorSet a_;
  CantorSet b_;
};

}  // namespace

void runSetMenu(std::istream& in, std::ostream& out) {
  SetSession(in, out).run();
}

}  // namespace lab1::cli
