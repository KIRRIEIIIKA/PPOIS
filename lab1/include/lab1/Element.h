#ifndef LAB1_ELEMENT_H
#define LAB1_ELEMENT_H

#include <memory>
#include <string>

namespace lab1 {

class CantorSet;

/**
 * @brief Элемент канторовского множества: атом (строка) или вложенное множество.
 *
 * Вложенное множество хранится по общему указателю на константный объект.
 * Так как изменить его после создания нельзя, копирование элемента безопасно и дёшево.
 */
class Element {
 public:
  Element(std::string atom);         ///< Элемент-атом из строки.
  Element(const char* atom);         ///< Элемент-атом из литерала: `set.add("a")`.
  Element(const CantorSet& set);     ///< Элемент — вложенное множество.

  bool isSet() const;                ///< Является ли элемент множеством.
  const std::string& atom() const;   ///< Строка атома (пустая, если элемент — множество).
  /// Вложенное множество. @throw std::logic_error если элемент — атом.
  const CantorSet& set() const;

  std::string toString() const;      ///< Запись элемента, например "a" или "{a, b}".

 private:
  std::string atom_;
  std::shared_ptr<const CantorSet> set_;
};

bool operator==(const Element& lhs, const Element& rhs);  ///< Равенство элементов.
bool operator!=(const Element& lhs, const Element& rhs);  ///< Неравенство элементов.

}  // namespace lab1

#endif  // LAB1_ELEMENT_H
