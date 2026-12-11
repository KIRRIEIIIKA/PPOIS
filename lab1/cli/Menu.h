#ifndef LAB1_CLI_MENU_H
#define LAB1_CLI_MENU_H

#include <functional>
#include <iosfwd>
#include <string>
#include <vector>

namespace lab1::cli {

/// Пункт меню: заголовок и действие.
struct MenuItem {
  std::string title;              ///< Текст пункта.
  std::function<void()> action;   ///< Что выполнить при выборе.
};

/**
 * @brief Показывает меню и выполняет выбранные пункты, пока не выбран "0" или не закончился ввод.
 *
 * Исключения из действий перехватываются и печатаются как сообщение об ошибке.
 */
void runMenu(std::istream& in, std::ostream& out, const std::string& title, const std::vector<MenuItem>& items);

/// Печатает приглашение и читает строку. @throw std::runtime_error если ввод закончился.
std::string promptLine(std::istream& in, std::ostream& out, const std::string& message);

}  // namespace lab1::cli

#endif  // LAB1_CLI_MENU_H
