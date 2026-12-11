#ifndef LAB1_CANTORSET_H
#define LAB1_CANTORSET_H

#include <cstddef>
#include <iosfwd>
#include <string>
#include <vector>

#include "lab1/Element.h"

namespace lab1 {

/**
 * @brief Неориентированное канторовское множество.
 *
 * Элементы не повторяются, порядок не важен; элементом может быть другое множество.
 * Ресурсами управляют std::vector и std::shared_ptr (RAII), поэтому копирование
 * и уничтожение выполняют операции по умолчанию.
 */
class CantorSet {
 public:
  /// Наибольшая мощность множества, для которой разрешено строить булеан (2^16 подмножеств).
  static constexpr std::size_t kMaxPowerSetSize = 16;

  CantorSet() = default;                                ///< Пустое множество.
  CantorSet(const CantorSet&) = default;                ///< Конструктор копирования.
  CantorSet(CantorSet&&) noexcept = default;            ///< Конструктор перемещения.
  CantorSet& operator=(const CantorSet&) = default;     ///< Присваивание копированием.
  CantorSet& operator=(CantorSet&&) noexcept = default; ///< Присваивание перемещением.
  ~CantorSet() = default;

  /// Строит множество из строки вида "{a, b, {a, b}, {}}". @throw std::invalid_argument при ошибке.
  static CantorSet fromString(const std::string& text);
  /// Строит один элемент из строки: "a" или "{a, b}". @throw std::invalid_argument при ошибке.
  static Element parseElement(const std::string& text);

  bool isEmpty() const;                       ///< Проверка на пустое множество.
  std::size_t size() const;                   ///< Мощность множества.
  bool add(const Element& element);           ///< Добавляет элемент; false, если он уже был.
  bool remove(const Element& element);        ///< Удаляет элемент; false, если его не было.
  bool contains(const Element& element) const;///< Проверка принадлежности элемента.
  bool operator[](const Element& element) const;  ///< То же, что contains: `set["a"]`.

  CantorSet& operator+=(const CantorSet& rhs);  ///< Объединение с присваиванием.
  CantorSet& operator*=(const CantorSet& rhs);  ///< Пересечение с присваиванием.
  CantorSet& operator-=(const CantorSet& rhs);  ///< Разность с присваиванием.

  /// Булеан — множество всех подмножеств. @throw std::length_error если мощность больше kMaxPowerSetSize.
  CantorSet powerSet() const;

  const std::vector<Element>& elements() const;  ///< Элементы в порядке добавления.
  std::string toString() const;                  ///< Запись вида "{a, {b}}".

 private:
  CantorSet subsetByMask(std::size_t mask) const;

  std::vector<Element> elements_;
};

CantorSet operator+(CantorSet lhs, const CantorSet& rhs);  ///< Объединение.
CantorSet operator*(CantorSet lhs, const CantorSet& rhs);  ///< Пересечение.
CantorSet operator-(CantorSet lhs, const CantorSet& rhs);  ///< Разность.

bool operator==(const CantorSet& lhs, const CantorSet& rhs);  ///< Равенство без учёта порядка.
bool operator!=(const CantorSet& lhs, const CantorSet& rhs);  ///< Неравенство.

std::ostream& operator<<(std::ostream& out, const CantorSet& set);  ///< Запись в поток.
/// Чтение множества из потока (до закрывающей скобки). При ошибке выставляет failbit.
std::istream& operator>>(std::istream& in, CantorSet& set);

}  // namespace lab1

#endif  // LAB1_CANTORSET_H
