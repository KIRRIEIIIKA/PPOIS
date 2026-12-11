#include "lab1/Element.h"

#include <stdexcept>
#include <utility>

#include "lab1/CantorSet.h"

namespace lab1 {

Element::Element(std::string atom) : atom_(std::move(atom)) {}

Element::Element(const char* atom) : atom_(atom) {}

Element::Element(const CantorSet& set) : set_(std::make_shared<const CantorSet>(set)) {}

bool Element::isSet() const {
  return set_ != nullptr;
}

const std::string& Element::atom() const {
  return atom_;
}

const CantorSet& Element::set() const {
  if (!set_) {
    throw std::logic_error("Элемент является атомом, а не множеством");
  }
  return *set_;
}

std::string Element::toString() const {
  return isSet() ? set_->toString() : atom_;
}

bool operator==(const Element& lhs, const Element& rhs) {
  if (lhs.isSet() != rhs.isSet()) {
    return false;
  }
  return lhs.isSet() ? lhs.set() == rhs.set() : lhs.atom() == rhs.atom();
}

bool operator!=(const Element& lhs, const Element& rhs) {
  return !(lhs == rhs);
}

}  // namespace lab1
