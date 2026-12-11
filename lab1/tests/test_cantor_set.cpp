#include <catch2/catch_test_macros.hpp>
#include <sstream>
#include <stdexcept>

#include "lab1/CantorSet.h"

using lab1::CantorSet;
using lab1::Element;

namespace {
CantorSet parse(const std::string& text) { return CantorSet::fromString(text); }
}  // namespace

TEST_CASE("CantorSet empty set") {
  const CantorSet set;
  CHECK(set.isEmpty());
  CHECK(set.size() == 0);
  CHECK(set.toString() == "{}");
}

TEST_CASE("CantorSet parsing the example from the task") {
  const CantorSet set = parse("{a, b, c, {a, b}, {}, {a, {c}}}");
  CHECK(set.size() == 6);
  CHECK(set["a"]);
  CHECK(set[CantorSet::parseElement("{a, b}")]);
  CHECK(set[CantorSet::parseElement("{b, a}")]);
  CHECK(set[CantorSet::parseElement("{}")]);
  CHECK(set[CantorSet::parseElement("{a, {c}}")]);
  CHECK_FALSE(set["d"]);
  CHECK_FALSE(set[CantorSet::parseElement("{c}")]);
}

TEST_CASE("CantorSet parsing spaces and duplicates") {
  CHECK(parse("  {  a ,b,\t{ } }  ") == parse("{a, b, {}}"));
  CHECK(parse("{a, a, b}").size() == 2);
}

TEST_CASE("CantorSet parse errors") {
  CHECK_THROWS_AS(parse(""), std::invalid_argument);
  CHECK_THROWS_AS(parse("a"), std::invalid_argument);
  CHECK_THROWS_AS(parse("{a, b"), std::invalid_argument);
  CHECK_THROWS_AS(parse("{a,}"), std::invalid_argument);
  CHECK_THROWS_AS(parse("{,a}"), std::invalid_argument);
  CHECK_THROWS_AS(parse("{a b}"), std::invalid_argument);
  CHECK_THROWS_AS(parse("{a}}"), std::invalid_argument);
  CHECK_THROWS_AS(parse("{{a}"), std::invalid_argument);
  CHECK_THROWS_AS(CantorSet::parseElement(""), std::invalid_argument);
  CHECK_THROWS_AS(CantorSet::parseElement("a, b"), std::invalid_argument);
}

TEST_CASE("CantorSet equality ignores order") {
  CHECK(parse("{a, b, {c, d}}") == parse("{{d, c}, b, a}"));
  CHECK(parse("{a, b}") != parse("{a, c}"));
  CHECK(parse("{a}") != parse("{a, b}"));
  CHECK(parse("{a}") != parse("{{a}}"));
  CHECK(parse("{}") != parse("{{}}"));
}

TEST_CASE("CantorSet add and remove") {
  CantorSet set;
  CHECK(set.add("a"));
  CHECK_FALSE(set.add("a"));
  CHECK(set.add(CantorSet::parseElement("{a}")));
  CHECK(set.size() == 2);
  CHECK(set.remove("a"));
  CHECK_FALSE(set.remove("a"));
  CHECK(set.remove(CantorSet::parseElement("{a}")));
  CHECK(set.isEmpty());
}

TEST_CASE("CantorSet element") {
  const Element atom("x");
  const Element nested(parse("{x}"));
  CHECK_FALSE(atom.isSet());
  CHECK(nested.isSet());
  CHECK(atom.atom() == "x");
  CHECK(nested.set() == parse("{x}"));
  CHECK_THROWS_AS(atom.set(), std::logic_error);
  CHECK(atom != nested);
  CHECK(atom == Element(std::string("x")));
  CHECK(nested.toString() == "{x}");
}

TEST_CASE("CantorSet union") {
  CHECK(parse("{a, b}") + parse("{b, c}") == parse("{a, b, c}"));
  CHECK(parse("{}") + parse("{a}") == parse("{a}"));
  CantorSet set = parse("{a, {b}}");
  set += set;
  CHECK(set == parse("{a, {b}}"));
}

TEST_CASE("CantorSet intersection") {
  CHECK(parse("{a, b, {c}}") * parse("{b, {c}, d}") == parse("{b, {c}}"));
  CHECK(parse("{a}") * parse("{b}") == parse("{}"));
  CantorSet set = parse("{a, b}");
  set *= set;
  CHECK(set == parse("{a, b}"));
}

TEST_CASE("CantorSet difference") {
  CHECK(parse("{a, b, {c}}") - parse("{b, {c}}") == parse("{a}"));
  CHECK(parse("{a}") - parse("{}") == parse("{a}"));
  CantorSet set = parse("{a, b}");
  set -= set;
  CHECK(set.isEmpty());
}

TEST_CASE("CantorSet power set") {
  CHECK(parse("{}").powerSet() == parse("{{}}"));
  CHECK(parse("{a}").powerSet() == parse("{{}, {a}}"));
  CHECK(parse("{a, b}").powerSet() == parse("{{}, {a}, {b}, {a, b}}"));
  CHECK(parse("{a, b, c}").powerSet().size() == 8);
  CHECK(parse("{a, {b}}").powerSet().size() == 4);
}

TEST_CASE("CantorSet power set too large") {
  CantorSet big;
  for (std::size_t i = 0; i <= CantorSet::kMaxPowerSetSize; ++i) {
    big.add(std::to_string(i));
  }
  CHECK_THROWS_AS(big.powerSet(), std::length_error);
}

TEST_CASE("CantorSet copy independence") {
  const CantorSet original = parse("{a, {b}}");
  CantorSet copy(original);
  CantorSet assigned;
  assigned = original;
  copy.add("z");
  CHECK(original.size() == 2);
  CHECK(assigned == original);
  CHECK(copy.size() == 3);
  const CantorSet& self = assigned;
  assigned = self;
  CHECK(assigned == original);
  CantorSet moved(std::move(copy));
  CHECK(moved.size() == 3);
}

TEST_CASE("CantorSet streams") {
  std::ostringstream out;
  out << parse("{a, {b, c}, {}}");
  CHECK(out.str() == "{a, {b, c}, {}}");

  std::istringstream in("  {a, {b}}   {c}");
  CantorSet first;
  CantorSet second;
  in >> first >> second;
  CHECK(first == parse("{a, {b}}"));
  CHECK(second == parse("{c}"));
}

TEST_CASE("CantorSet stream read errors") {
  CantorSet set;
  std::istringstream notSet("abc");
  CHECK_FALSE(static_cast<bool>(notSet >> set));
  std::istringstream closing("}");
  CHECK_FALSE(static_cast<bool>(closing >> set));
  std::istringstream unbalanced("{a, {b}");
  CHECK_FALSE(static_cast<bool>(unbalanced >> set));
  std::istringstream badContent("{a b}");
  CHECK_FALSE(static_cast<bool>(badContent >> set));
}
