#include "lab1/BigInt.h"

#include <algorithm>
#include <cctype>
#include <istream>
#include <limits>
#include <ostream>
#include <stdexcept>
#include <utility>

namespace lab1 {
namespace {

using Digits = std::vector<std::uint32_t>;

constexpr std::uint32_t kBase = 1000000000;
constexpr std::size_t kBaseDigits = 9;
constexpr unsigned long long kUnsignedMax = std::numeric_limits<unsigned long long>::max();

void trim(Digits& digits) {
  while (!digits.empty() && digits.back() == 0) {
    digits.pop_back();
  }
}

int compareMagnitude(const Digits& left, const Digits& right) {
  if (left.size() != right.size()) {
    return left.size() < right.size() ? -1 : 1;
  }
  for (std::size_t i = left.size(); i-- > 0;) {
    if (left[i] != right[i]) {
      return left[i] < right[i] ? -1 : 1;
    }
  }
  return 0;
}

Digits addMagnitude(const Digits& left, const Digits& right) {
  Digits sum;
  const std::size_t length = std::max(left.size(), right.size());
  std::uint32_t carry = 0;
  for (std::size_t i = 0; i < length || carry != 0; ++i) {
    std::uint32_t total = carry;
    total += i < left.size() ? left[i] : 0;
    total += i < right.size() ? right[i] : 0;
    carry = total >= kBase ? 1 : 0;
    sum.push_back(total - carry * kBase);
  }
  return sum;
}

// Требует left >= right по модулю.
Digits subMagnitude(const Digits& left, const Digits& right) {
  Digits difference(left.size());
  std::int64_t borrow = 0;
  for (std::size_t i = 0; i < left.size(); ++i) {
    std::int64_t current = static_cast<std::int64_t>(left[i]) - borrow;
    current -= i < right.size() ? right[i] : 0;
    borrow = current < 0 ? 1 : 0;
    difference[i] = static_cast<std::uint32_t>(current + borrow * kBase);
  }
  trim(difference);
  return difference;
}

Digits mulSmall(const Digits& digits, std::uint32_t factor) {
  Digits product;
  std::uint64_t carry = 0;
  for (std::size_t i = 0; i < digits.size() || carry != 0; ++i) {
    std::uint64_t current = carry;
    if (i < digits.size()) {
      current += static_cast<std::uint64_t>(digits[i]) * factor;
    }
    product.push_back(static_cast<std::uint32_t>(current % kBase));
    carry = current / kBase;
  }
  trim(product);
  return product;
}

Digits mulMagnitude(const Digits& left, const Digits& right) {
  if (left.empty() || right.empty()) {
    return {};
  }
  Digits product(left.size() + right.size(), 0);
  for (std::size_t i = 0; i < left.size(); ++i) {
    std::uint64_t carry = 0;
    for (std::size_t j = 0; j < right.size() || carry != 0; ++j) {
      std::uint64_t current = product[i + j] + carry;
      if (j < right.size()) {
        current += static_cast<std::uint64_t>(left[i]) * right[j];
      }
      product[i + j] = static_cast<std::uint32_t>(current % kBase);
      carry = current / kBase;
    }
  }
  trim(product);
  return product;
}

// Бинарным поиском находит наибольшую цифру q, для которой divisor * q <= remainder.
std::uint32_t findQuotientDigit(const Digits& remainder, const Digits& divisor) {
  std::uint32_t low = 0;
  std::uint32_t high = kBase - 1;
  while (low < high) {
    const std::uint32_t middle = low + (high - low + 1) / 2;
    if (compareMagnitude(mulSmall(divisor, middle), remainder) <= 0) {
      low = middle;
    } else {
      high = middle - 1;
    }
  }
  return low;
}

// Деление «в столбик»: возвращает частное; divisor не должен быть нулём.
Digits divMagnitude(const Digits& dividend, const Digits& divisor) {
  Digits quotient(dividend.size(), 0);
  Digits remainder;
  for (std::size_t i = dividend.size(); i-- > 0;) {
    remainder.insert(remainder.begin(), dividend[i]);
    trim(remainder);
    quotient[i] = findQuotientDigit(remainder, divisor);
    remainder = subMagnitude(remainder, mulSmall(divisor, quotient[i]));
  }
  trim(quotient);
  return quotient;
}

std::size_t signLength(const std::string& text) {
  return !text.empty() && (text[0] == '-' || text[0] == '+') ? 1 : 0;
}

void validateNumber(const std::string& text, std::size_t start) {
  const auto isDigit = [](char symbol) { return std::isdigit(static_cast<unsigned char>(symbol)) != 0; };
  if (start >= text.size() || !std::all_of(text.begin() + start, text.end(), isDigit)) {
    throw std::invalid_argument("Неверный формат длинного целого: \"" + text + "\"");
  }
}

// Собирает модуль в unsigned long long; бросает overflow_error, если он не помещается.
unsigned long long toUnsigned(const Digits& digits) {
  unsigned long long magnitude = 0;
  for (std::size_t i = digits.size(); i-- > 0;) {
    if (magnitude > (kUnsignedMax - digits[i]) / kBase) {
      throw std::overflow_error("Число не помещается в long long");
    }
    magnitude = magnitude * kBase + digits[i];
  }
  return magnitude;
}

}  // namespace

BigInt::BigInt(long long value) : negative_(value < 0) {
  const auto raw = static_cast<unsigned long long>(value);
  unsigned long long magnitude = negative_ ? 0ULL - raw : raw;
  while (magnitude != 0) {
    digits_.push_back(static_cast<std::uint32_t>(magnitude % kBase));
    magnitude /= kBase;
  }
}

BigInt::BigInt(const std::string& text) {
  const std::size_t start = signLength(text);
  validateNumber(text, start);
  negative_ = !text.empty() && text[0] == '-';
  std::size_t end = text.size();
  while (end > start) {
    const std::size_t length = std::min(kBaseDigits, end - start);
    digits_.push_back(static_cast<std::uint32_t>(std::stoul(text.substr(end - length, length))));
    end -= length;
  }
  normalize();
}

void BigInt::normalize() {
  trim(digits_);
  if (digits_.empty()) {
    negative_ = false;
  }
}

BigInt::operator long long() const {
  const unsigned long long magnitude = toUnsigned(digits_);
  const auto maxPositive = static_cast<unsigned long long>(std::numeric_limits<long long>::max());
  if (magnitude > maxPositive + (negative_ ? 1 : 0)) {
    throw std::overflow_error("Число не помещается в long long");
  }
  return negative_ ? static_cast<long long>(0ULL - magnitude) : static_cast<long long>(magnitude);
}

BigInt BigInt::operator-() const {
  BigInt result(*this);
  result.negative_ = !isZero() && !negative_;
  return result;
}

BigInt& BigInt::operator+=(const BigInt& rhs) {
  if (negative_ == rhs.negative_) {
    digits_ = addMagnitude(digits_, rhs.digits_);
    return *this;
  }
  if (compareMagnitude(digits_, rhs.digits_) >= 0) {
    digits_ = subMagnitude(digits_, rhs.digits_);
  } else {
    digits_ = subMagnitude(rhs.digits_, digits_);
    negative_ = rhs.negative_;
  }
  normalize();
  return *this;
}

BigInt& BigInt::operator-=(const BigInt& rhs) {
  return *this += -rhs;
}

BigInt& BigInt::operator*=(const BigInt& rhs) {
  const bool resultNegative = negative_ != rhs.negative_;
  digits_ = mulMagnitude(digits_, rhs.digits_);
  negative_ = resultNegative;
  normalize();
  return *this;
}

BigInt& BigInt::operator/=(const BigInt& rhs) {
  if (rhs.isZero()) {
    throw std::domain_error("Деление на ноль");
  }
  const bool resultNegative = negative_ != rhs.negative_;
  digits_ = divMagnitude(digits_, rhs.digits_);
  negative_ = resultNegative;
  normalize();
  return *this;
}

BigInt& BigInt::operator++() {
  return *this += 1;
}

BigInt BigInt::operator++(int) {
  BigInt previous(*this);
  ++*this;
  return previous;
}

BigInt& BigInt::operator--() {
  return *this -= 1;
}

BigInt BigInt::operator--(int) {
  BigInt previous(*this);
  --*this;
  return previous;
}

bool BigInt::isZero() const {
  return digits_.empty();
}

bool BigInt::isNegative() const {
  return negative_;
}

int BigInt::compareTo(const BigInt& other) const {
  if (negative_ != other.negative_) {
    return negative_ ? -1 : 1;
  }
  const int order = compareMagnitude(digits_, other.digits_);
  return negative_ ? -order : order;
}

std::string BigInt::toString() const {
  if (digits_.empty()) {
    return "0";
  }
  std::string text = negative_ ? "-" : "";
  text += std::to_string(digits_.back());
  for (std::size_t i = digits_.size() - 1; i-- > 0;) {
    const std::string chunk = std::to_string(digits_[i]);
    text += std::string(kBaseDigits - chunk.size(), '0') + chunk;
  }
  return text;
}

BigInt operator+(BigInt lhs, const BigInt& rhs) {
  lhs += rhs;
  return lhs;
}

BigInt operator-(BigInt lhs, const BigInt& rhs) {
  lhs -= rhs;
  return lhs;
}

BigInt operator*(BigInt lhs, const BigInt& rhs) {
  lhs *= rhs;
  return lhs;
}

BigInt operator/(BigInt lhs, const BigInt& rhs) {
  lhs /= rhs;
  return lhs;
}

bool operator==(const BigInt& lhs, const BigInt& rhs) { return lhs.compareTo(rhs) == 0; }
bool operator!=(const BigInt& lhs, const BigInt& rhs) { return lhs.compareTo(rhs) != 0; }
bool operator<(const BigInt& lhs, const BigInt& rhs) { return lhs.compareTo(rhs) < 0; }
bool operator<=(const BigInt& lhs, const BigInt& rhs) { return lhs.compareTo(rhs) <= 0; }
bool operator>(const BigInt& lhs, const BigInt& rhs) { return lhs.compareTo(rhs) > 0; }
bool operator>=(const BigInt& lhs, const BigInt& rhs) { return lhs.compareTo(rhs) >= 0; }

std::ostream& operator<<(std::ostream& out, const BigInt& value) {
  return out << value.toString();
}

std::istream& operator>>(std::istream& in, BigInt& value) {
  std::string token;
  if (!(in >> token)) {
    return in;
  }
  try {
    value = BigInt(token);
  } catch (const std::invalid_argument&) {
    in.setstate(std::ios::failbit);
  }
  return in;
}

}  // namespace lab1
