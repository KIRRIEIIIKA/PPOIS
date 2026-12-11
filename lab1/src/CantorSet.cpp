#include "lab1/CantorSet.h"

#include <algorithm>
#include <cctype>
#include <istream>
#include <ostream>
#include <stdexcept>
#include <string_view>
#include <utility>

namespace lab1 {
namespace {

constexpr char kOpenBrace = '{';
constexpr char kCloseBrace = '}';
constexpr char kSeparator = ',';
constexpr std::string_view kDelimiters = "{},";

// Рекурсивный спуск по грамматике:
//   set     := '{' [ element { ',' element } ] '}'
//   element := set | atom
//   atom    := один или больше символов, кроме пробелов, '{', '}' и ','
class SetParser {
 public:
  explicit SetParser(std::string text) : text_(std::move(text)) {}

  CantorSet parseSet() {
    CantorSet set = readSet();
    ensureFinished();
    return set;
  }

  Element parseElement() {
    Element element = readElement();
    ensureFinished();
    return element;
  }

 private:
  CantorSet readSet() {
    CantorSet set;
    expect(kOpenBrace);
    skipSpaces();
    if (peek() == kCloseBrace) {
      ++pos_;
      return set;
    }
    do {
      set.add(readElement());
      skipSpaces();
    } while (consume(kSeparator));
    expect(kCloseBrace);
    return set;
  }

  Element readElement() {
    skipSpaces();
    if (peek() == kOpenBrace) {
      return Element(readSet());
    }
    return Element(readAtom());
  }

  std::string readAtom() {
    const std::size_t start = pos_;
    while (pos_ < text_.size() && isAtomChar(text_[pos_])) {
      ++pos_;
    }
    if (start == pos_) {
      fail("ожидался элемент");
    }
    return text_.substr(start, pos_ - start);
  }

  static bool isAtomChar(char symbol) {
    const bool isSpace = std::isspace(static_cast<unsigned char>(symbol)) != 0;
    return !isSpace && kDelimiters.find(symbol) == std::string_view::npos;
  }

  char peek() const { return pos_ < text_.size() ? text_[pos_] : '\0'; }

  void skipSpaces() {
    while (pos_ < text_.size() && std::isspace(static_cast<unsigned char>(text_[pos_])) != 0) {
      ++pos_;
    }
  }

  bool consume(char symbol) {
    if (peek() != symbol) {
      return false;
    }
    ++pos_;
    return true;
  }

  void expect(char symbol) {
    skipSpaces();
    if (!consume(symbol)) {
      fail(std::string("ожидался символ '") + symbol + "'");
    }
  }

  void ensureFinished() {
    skipSpaces();
    if (pos_ != text_.size()) {
      fail("лишние символы после конца записи");
    }
  }

  [[noreturn]] void fail(const std::string& message) const {
    throw std::invalid_argument("Ошибка разбора в позиции " + std::to_string(pos_) + ": " + message);
  }

  std::string text_;
  std::size_t pos_ = 0;
};

// Читает из потока текст от первой '{' до парной '}'. Возвращает false, если это невозможно.
bool readBalancedBraces(std::istream& in, std::string& text) {
  int depth = 0;
  char symbol = '\0';
  in >> std::ws;
  while (in.get(symbol)) {
    text += symbol;
    depth += (symbol == kOpenBrace ? 1 : 0) - (symbol == kCloseBrace ? 1 : 0);
    if (depth <= 0) {
      return depth == 0 && text.front() == kOpenBrace;
    }
  }
  return false;
}

}  // namespace

CantorSet CantorSet::fromString(const std::string& text) {
  return SetParser(text).parseSet();
}

Element CantorSet::parseElement(const std::string& text) {
  return SetParser(text).parseElement();
}

bool CantorSet::isEmpty() const {
  return elements_.empty();
}

std::size_t CantorSet::size() const {
  return elements_.size();
}

bool CantorSet::add(const Element& element) {
  if (contains(element)) {
    return false;
  }
  elements_.push_back(element);
  return true;
}

bool CantorSet::remove(const Element& element) {
  const auto position = std::find(elements_.cbegin(), elements_.cend(), element);
  if (position == elements_.cend()) {
    return false;
  }
  elements_.erase(position);
  return true;
}

bool CantorSet::contains(const Element& element) const {
  return std::find(elements_.cbegin(), elements_.cend(), element) != elements_.cend();
}

bool CantorSet::operator[](const Element& element) const {
  return contains(element);
}

CantorSet& CantorSet::operator+=(const CantorSet& rhs) {
  const CantorSet other = rhs;  // копия защищает от случая a += a
  for (const Element& element : other.elements_) {
    add(element);
  }
  return *this;
}

CantorSet& CantorSet::operator*=(const CantorSet& rhs) {
  const CantorSet other = rhs;
  const auto isMissing = [&other](const Element& element) { return !other.contains(element); };
  elements_.erase(std::remove_if(elements_.begin(), elements_.end(), isMissing), elements_.end());
  return *this;
}

CantorSet& CantorSet::operator-=(const CantorSet& rhs) {
  const CantorSet other = rhs;
  for (const Element& element : other.elements_) {
    remove(element);
  }
  return *this;
}

CantorSet CantorSet::powerSet() const {
  if (size() > kMaxPowerSetSize) {
    throw std::length_error("Булеан слишком велик: допустимо не более " + std::to_string(kMaxPowerSetSize) +
                            " элементов");
  }
  CantorSet result;
  const std::size_t subsetCount = std::size_t{1} << size();
  for (std::size_t mask = 0; mask < subsetCount; ++mask) {
    result.elements_.emplace_back(subsetByMask(mask));  // подмножества заведомо различны
  }
  return result;
}

// Бит i маски равен 1 — i-й элемент входит в подмножество.
CantorSet CantorSet::subsetByMask(std::size_t mask) const {
  CantorSet subset;
  for (std::size_t i = 0; i < elements_.size(); ++i) {
    if ((mask >> i) & 1U) {
      subset.elements_.push_back(elements_[i]);
    }
  }
  return subset;
}

const std::vector<Element>& CantorSet::elements() const {
  return elements_;
}

std::string CantorSet::toString() const {
  std::string text(1, kOpenBrace);
  for (std::size_t i = 0; i < elements_.size(); ++i) {
    text += i == 0 ? "" : ", ";
    text += elements_[i].toString();
  }
  return text + kCloseBrace;
}

CantorSet operator+(CantorSet lhs, const CantorSet& rhs) {
  lhs += rhs;
  return lhs;
}

CantorSet operator*(CantorSet lhs, const CantorSet& rhs) {
  lhs *= rhs;
  return lhs;
}

CantorSet operator-(CantorSet lhs, const CantorSet& rhs) {
  lhs -= rhs;
  return lhs;
}

bool operator==(const CantorSet& lhs, const CantorSet& rhs) {
  if (lhs.size() != rhs.size()) {
    return false;
  }
  const auto& items = lhs.elements();
  return std::all_of(items.begin(), items.end(), [&rhs](const Element& element) { return rhs.contains(element); });
}

bool operator!=(const CantorSet& lhs, const CantorSet& rhs) {
  return !(lhs == rhs);
}

std::ostream& operator<<(std::ostream& out, const CantorSet& set) {
  return out << set.toString();
}

std::istream& operator>>(std::istream& in, CantorSet& set) {
  std::string text;
  if (!readBalancedBraces(in, text)) {
    in.setstate(std::ios::failbit);
    return in;
  }
  try {
    set = CantorSet::fromString(text);
  } catch (const std::invalid_argument&) {
    in.setstate(std::ios::failbit);
  }
  return in;
}

}  // namespace lab1
