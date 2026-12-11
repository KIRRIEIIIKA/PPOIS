#ifndef LAB1_CLI_MAINMENU_H
#define LAB1_CLI_MAINMENU_H

#include <iosfwd>

namespace lab1::cli {

/// Главное меню: выбор между длинным целым и множеством.
void runMainMenu(std::istream& in, std::ostream& out);

}  // namespace lab1::cli

#endif  // LAB1_CLI_MAINMENU_H
