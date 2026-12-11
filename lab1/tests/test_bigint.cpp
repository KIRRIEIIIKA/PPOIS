#include <catch2/catch_test_macros.hpp>
#include <limits>
#include <sstream>
#include <stdexcept>

#include "lab1/BigInt.h"

using lab1::BigInt;

namespace {
const char* const kA = "123456789012345678901234567890";
const char* const kB = "987654321098765432109876543210";
const char* const kC = "98765432109876543210";
}  // namespace

TEST_CASE("BigInt construction and string form") {
  CHECK(BigInt().toString() == "0");
  CHECK(BigInt(0).isZero());
  CHECK(BigInt(-42).toString() == "-42");
  CHECK(BigInt(1000000000LL).toString() == "1000000000");
  CHECK(BigInt(std::numeric_limits<long long>::min()).toString() == "-9223372036854775808");
  CHECK(BigInt(kA).toString() == kA);
  CHECK(BigInt("+17").toString() == "17");
  CHECK(BigInt("000123").toString() == "123");
  CHECK(BigInt("-0").toString() == "0");
  CHECK_FALSE(BigInt("-0").isNegative());
  CHECK(BigInt("-5").isNegative());
}

TEST_CASE("BigInt invalid string") {
  CHECK_THROWS_AS(BigInt(""), std::invalid_argument);
  CHECK_THROWS_AS(BigInt("-"), std::invalid_argument);
  CHECK_THROWS_AS(BigInt("12a"), std::invalid_argument);
  CHECK_THROWS_AS(BigInt("1 2"), std::invalid_argument);
}

TEST_CASE("BigInt conversion to long long") {
  CHECK(static_cast<long long>(BigInt(123)) == 123);
  CHECK(static_cast<long long>(BigInt(-123)) == -123);
  CHECK(static_cast<long long>(BigInt()) == 0);
  CHECK(static_cast<long long>(BigInt(std::numeric_limits<long long>::max())) == std::numeric_limits<long long>::max());
  CHECK(static_cast<long long>(BigInt(std::numeric_limits<long long>::min())) == std::numeric_limits<long long>::min());
  CHECK_THROWS_AS(static_cast<long long>(BigInt("9223372036854775808")), std::overflow_error);
  CHECK_THROWS_AS(static_cast<long long>(BigInt("-9223372036854775809")), std::overflow_error);
  CHECK_THROWS_AS(static_cast<long long>(BigInt("99999999999999999999999999999")), std::overflow_error);
}

TEST_CASE("BigInt addition") {
  CHECK(BigInt(kA) + BigInt(kB) == BigInt("1111111110111111111011111111100"));
  CHECK(BigInt("999999999") + BigInt(1) == BigInt("1000000000"));
  CHECK(BigInt("999999999999999999999999999") + 1 == BigInt("1000000000000000000000000000"));
  CHECK(BigInt(5) + BigInt(-5) == BigInt(0));
  CHECK(BigInt(-7) + BigInt(3) == BigInt(-4));
  CHECK(BigInt(7) + BigInt(-10) == BigInt(-3));
  CHECK(BigInt(-7) + BigInt(-3) == BigInt(-10));
  CHECK(BigInt(kA) + 5 == BigInt("123456789012345678901234567895"));
  CHECK(5 + BigInt(kA) == BigInt("123456789012345678901234567895"));
}

TEST_CASE("BigInt subtraction") {
  CHECK(BigInt(kA) - BigInt(kB) == BigInt("-864197532086419753208641975320"));
  CHECK(BigInt(kB) - BigInt(kA) == BigInt("864197532086419753208641975320"));
  CHECK(BigInt("1000000000") - BigInt(1) == BigInt("999999999"));
  CHECK(BigInt(0) - BigInt(5) == BigInt(-5));
  CHECK(BigInt(-3) - BigInt(-3) == BigInt(0));
  CHECK(BigInt(kA) - 1 == BigInt("123456789012345678901234567889"));
}

TEST_CASE("BigInt multiplication") {
  const BigInt expected("121932631137021795226185032733622923332237463801111263526900");
  CHECK(BigInt(kA) * BigInt(kB) == expected);
  CHECK(BigInt(kA) * 0 == BigInt(0));
  CHECK(BigInt(0) * BigInt(kA) == BigInt(0));
  CHECK(BigInt(-4) * BigInt(5) == BigInt(-20));
  CHECK(BigInt(-4) * BigInt(-5) == BigInt(20));
  CHECK(BigInt("1000000000000000000") * BigInt("1000000000000000000") ==
        BigInt("1000000000000000000000000000000000000"));
  CHECK(BigInt(kA) * -2 == BigInt("-246913578024691357802469135780"));
}

TEST_CASE("BigInt factorial of 30") {
  BigInt factorial(1);
  for (int i = 2; i <= 30; ++i) {
    factorial *= i;
  }
  CHECK(factorial.toString() == "265252859812191058636308480000000");
}

TEST_CASE("BigInt division") {
  CHECK(BigInt(kA) / BigInt(kC) == BigInt("1249999988"));
  CHECK(BigInt("-" + std::string(kA)) / BigInt(kC) == BigInt("-1249999988"));
  CHECK(BigInt(kA) / BigInt("-" + std::string(kC)) == BigInt("-1249999988"));
  CHECK(BigInt("-" + std::string(kA)) / BigInt("-" + std::string(kC)) == BigInt("1249999988"));
  CHECK(BigInt(kA) / 97 == BigInt("1272750402189130710322005854"));
  CHECK(BigInt(kB) / BigInt(kA) == BigInt(8));
  CHECK(BigInt(7) / BigInt(2) == BigInt(3));
  CHECK(BigInt(-7) / BigInt(2) == BigInt(-3));
  CHECK(BigInt(1) / BigInt(kA) == BigInt(0));
  CHECK(BigInt(0) / BigInt(5) == BigInt(0));
  CHECK((BigInt(kA) * BigInt(kC)) / BigInt(kC) == BigInt(kA));
}

TEST_CASE("BigInt division by zero") {
  CHECK_THROWS_AS(BigInt(1) / BigInt(0), std::domain_error);
  BigInt value(5);
  CHECK_THROWS_AS(value /= 0, std::domain_error);
}

TEST_CASE("BigInt compound assignment and aliasing") {
  BigInt value(10);
  value += 5;
  value -= 3;
  value *= 4;
  value /= 6;
  CHECK(value == BigInt(8));

  BigInt same(kA);
  same += same;
  CHECK(same == BigInt("246913578024691357802469135780"));
  same -= same;
  CHECK(same == BigInt(0));
  BigInt square(12);
  square *= square;
  CHECK(square == BigInt(144));
  square /= square;
  CHECK(square == BigInt(1));
}

TEST_CASE("BigInt increment and decrement") {
  BigInt value(-1);
  CHECK(++value == BigInt(0));
  CHECK(value++ == BigInt(0));
  CHECK(value == BigInt(1));
  CHECK(--value == BigInt(0));
  CHECK(value-- == BigInt(0));
  CHECK(value == BigInt(-1));
  BigInt border("999999999");
  ++border;
  CHECK(border == BigInt("1000000000"));
  --border;
  CHECK(border == BigInt("999999999"));
}

TEST_CASE("BigInt comparisons") {
  const BigInt small(-5);
  const BigInt big("100000000000000000000");
  CHECK(small < big);
  CHECK(small <= big);
  CHECK(big > small);
  CHECK(big >= small);
  CHECK(small != big);
  CHECK(big == BigInt("100000000000000000000"));
  CHECK(BigInt(-10) > BigInt(-20));
  CHECK(BigInt(-20) < BigInt(-10));
  CHECK(BigInt(3) >= BigInt(3));
  CHECK(BigInt(3) <= BigInt(3));
}

TEST_CASE("BigInt comparison with plain integer") {
  const BigInt value(100);
  CHECK(value > 99);
  CHECK(value >= 100);
  CHECK(value < 101);
  CHECK(value <= 100);
  CHECK(value == 100);
  CHECK(value != 99);
  CHECK(50 < value);
}

TEST_CASE("BigInt unary minus") {
  CHECK(-BigInt(5) == BigInt(-5));
  CHECK(-BigInt(-5) == BigInt(5));
  CHECK_FALSE((-BigInt(0)).isNegative());
}

TEST_CASE("BigInt copy and assignment") {
  const BigInt original(kA);
  BigInt copy(original);
  BigInt assigned;
  assigned = original;
  copy += 1;
  CHECK(original == BigInt(kA));
  CHECK(assigned == original);
  CHECK(copy != original);
  const BigInt& self = assigned;
  assigned = self;
  CHECK(assigned == original);
  BigInt moved(std::move(copy));
  CHECK(moved == BigInt(kA) + 1);
}

TEST_CASE("BigInt streams") {
  std::ostringstream out;
  out << BigInt(kA) << ' ' << BigInt(-7);
  CHECK(out.str() == std::string(kA) + " -7");

  std::istringstream in("-123456789012345678901234567890 42 abc");
  BigInt first;
  BigInt second;
  BigInt third;
  in >> first >> second;
  CHECK(first == BigInt("-123456789012345678901234567890"));
  CHECK(second == BigInt(42));
  in >> third;
  CHECK(in.fail());
  std::istringstream empty("");
  CHECK_FALSE(static_cast<bool>(empty >> third));
}
