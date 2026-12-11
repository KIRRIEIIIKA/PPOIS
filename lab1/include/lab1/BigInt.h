#ifndef LAB1_BIGINT_H
#define LAB1_BIGINT_H

#include <cstdint>
#include <iosfwd>
#include <string>
#include <vector>

namespace lab1 {

/**
 * @brief Длинное целое со знаком неограниченной длины.
 *
 * Число хранится как знак и модуль. Модуль — вектор «цифр» по основанию 10^9,
 * младшая цифра идёт первой. Ноль — пустой вектор со знаком «плюс».
 * Память освобождает std::vector (RAII), поэтому собственный деструктор не нужен,
 * а копирование выполняется автоматически сгенерированными операциями.
 */
class BigInt {
 public:
  /// Создаёт ноль.
  BigInt() = default;

  /// Неявное преобразование из обычного целого: позволяет писать `a + 5`.
  BigInt(long long value);

  /// Создаёт число из строки вида "-123". @throw std::invalid_argument при неверном формате.
  explicit BigInt(const std::string& text);

  BigInt(const BigInt&) = default;             ///< Конструктор копирования.
  BigInt(BigInt&&) noexcept = default;         ///< Конструктор перемещения.
  BigInt& operator=(const BigInt&) = default;  ///< Присваивание копированием.
  BigInt& operator=(BigInt&&) noexcept = default;  ///< Присваивание перемещением.
  ~BigInt() = default;

  /// Приведение к long long. @throw std::overflow_error если число не помещается.
  explicit operator long long() const;

  BigInt operator-() const;  ///< Унарный минус.

  BigInt& operator+=(const BigInt& rhs);  ///< Сложение с присваиванием.
  BigInt& operator-=(const BigInt& rhs);  ///< Вычитание с присваиванием.
  BigInt& operator*=(const BigInt& rhs);  ///< Умножение с присваиванием.
  /// Деление с присваиванием, результат усекается к нулю. @throw std::domain_error при делении на ноль.
  BigInt& operator/=(const BigInt& rhs);

  BigInt& operator++();    ///< Префиксный инкремент.
  BigInt operator++(int);  ///< Постфиксный инкремент.
  BigInt& operator--();    ///< Префиксный декремент.
  BigInt operator--(int);  ///< Постфиксный декремент.

  bool isZero() const;      ///< Проверка на ноль.
  bool isNegative() const;  ///< Проверка, что число меньше нуля.

  /// Сравнивает числа. @return -1, 0 или 1, если this меньше, равно или больше other.
  int compareTo(const BigInt& other) const;

  std::string toString() const;  ///< Десятичная запись числа.

 private:
  void normalize();

  std::vector<std::uint32_t> digits_;
  bool negative_ = false;
};

BigInt operator+(BigInt lhs, const BigInt& rhs);  ///< Сумма.
BigInt operator-(BigInt lhs, const BigInt& rhs);  ///< Разность.
BigInt operator*(BigInt lhs, const BigInt& rhs);  ///< Произведение.
BigInt operator/(BigInt lhs, const BigInt& rhs);  ///< Частное (усечение к нулю).

bool operator==(const BigInt& lhs, const BigInt& rhs);  ///< Равенство.
bool operator!=(const BigInt& lhs, const BigInt& rhs);  ///< Неравенство.
bool operator<(const BigInt& lhs, const BigInt& rhs);   ///< Меньше.
bool operator<=(const BigInt& lhs, const BigInt& rhs);  ///< Меньше или равно.
bool operator>(const BigInt& lhs, const BigInt& rhs);   ///< Больше.
bool operator>=(const BigInt& lhs, const BigInt& rhs);  ///< Больше или равно.

std::ostream& operator<<(std::ostream& out, const BigInt& value);  ///< Запись в поток.
/// Чтение из потока (одно слово). При неверном формате выставляет failbit.
std::istream& operator>>(std::istream& in, BigInt& value);

}  // namespace lab1

#endif  // LAB1_BIGINT_H
