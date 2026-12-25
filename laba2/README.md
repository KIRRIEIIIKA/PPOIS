# Lab 2: Rental domain model

Large OOP project for the domain **Rental**: equipment and vehicle hire (cars, bicycles, power tools, camping gear). Python 3, one class per file.

## Structure

- `rental/` - domain classes (one class per file); `rental/exceptions/` - custom exceptions (one per file);
- `cli/` - console menu, separated from the domain (`RentalMenu`, `RentalSystem`);
- `main.py` - entry point; `tests/` - pytest unit tests (coverage 100%).

## Run (Windows, cmd or PowerShell)

```
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements-dev.txt
python main.py
python -m pytest --cov=rental --cov=cli --cov-fail-under=90
python -m flake8 .
```

## Encapsulation

All fields of all domain classes are private (`self._name`, set in an explicit `__init__`) and exposed through explicit read-only `@property` getters. Fields change only through class methods; the few fields that may be assigned from outside have an explicit `@name.setter` (`Customer.license`, `Customer.blacklisted`, `PricingEngine.insurance`, `Vehicle.fuel_level`, `Car.automatic`). Collection fields (list/dict/set) are returned as copies. In `cli/`, `RentalMenu` keeps its state private and `RentalSystem` exposes read-only properties.

## Classes

Format: class | fields | methods | associated classes (used as a field type, method parameter, return value or created inside methods).

| Class | Description | Fields | Methods | Associations |
|---|---|---|---|---|
| Accessory | Аксессуар к аренде (шлем, замок и т.п.) с ценой и остатком на складе | 3 | 2 | - |
| Address | Почтовый адрес, проверка корректности и сравнение городов | 3 | 3 | - |
| AuditLog | Журнал аудита: записывает действия системы и ищет записи по тексту | 1 | 3 | - |
| Bicycle (extends RentalItem) | Велосипед: размер рамы, число передач, подбор по росту | 2 | 2 | - |
| Blacklist | Чёрный список клиентов с причинами блокировки | 1 | 4 | Customer |
| Branch | Филиал проката: адрес, склад, персонал, зарплатная ведомость | 4 | 4 | Address, Employee, Inventory |
| CampingGear (extends RentalItem) | Туристическое снаряжение: вместимость и вес, подходит ли для группы | 2 | 2 | - |
| Car (extends Vehicle) | Легковой автомобиль: число мест и тип коробки передач | 2 | 2 | - |
| Card | Банковская карта: маскировка номера, списание, пополнение, срок действия | 4 | 4 | Customer |
| Cashier (extends Employee) | Кассир, регистрирующий платежи | 1 | 1 | - |
| Category | Категория предметов с дневным тарифом и требованием прав | 3 | 2 | - |
| ContactInfo | Контакты клиента (email, телефон) и их валидация | 2 | 3 | - |
| Coupon | Купон на скидку с кодом, сроком действия и одноразовым использованием | 4 | 2 | Discount |
| Customer | Клиент: личные данные, контакты, адрес, водительские права | 7 | 6 | Address, ContactInfo, DriverLicense |
| CustomerRegistry | Реестр клиентов: регистрация, поиск, проверка допуска к аренде | 2 | 4 | Blacklist, Customer |
| DamageAssessor | Оценщик повреждений: создаёт акты, списывает ущерб с залога | 2 | 3 | Customer, DamageReport, Deposit, Insurance, Manager, RentalItem |
| DamageReport | Акт о повреждении предмета со стоимостью ущерба | 5 | 2 | Customer, Deposit, RentalItem |
| Deposit | Залог клиента: удержание, конфискация, возврат | 4 | 3 | Customer |
| Discount | Скидка в процентах с минимальным сроком аренды | 3 | 2 | - |
| DriverLicense | Водительское удостоверение: срок, категория, проверка номера | 4 | 4 | - |
| Employee | Сотрудник: должность, зарплата, повышение оклада | 4 | 2 | - |
| Insurance | Страховой план: стоимость в день, лимит, выплата | 3 | 3 | - |
| Inventory | Инвентарь: учёт предметов, поиск, доступные позиции, фильтр по категории | 2 | 5 | RentalItem, StorageLocation |
| Invoice | Счёт с позициями, налогом и итоговой суммой | 4 | 4 | Customer, InvoiceLine, Tax |
| InvoiceLine | Строка счёта: описание, цена, количество | 3 | 1 | - |
| ItemCondition | Состояние предмета: оценка износа, ремонт, пригодность | 2 | 3 | - |
| LateFee | Штраф за просрочку возврата с льготными днями и множителем | 3 | 2 | Category |
| LoyaltyCard | Карта лояльности: баллы, уровень, скидка по уровню | 4 | 4 | Customer |
| LoyaltyService | Сервис лояльности: выдача карт, начисление баллов, расчёт скидки | 1 | 3 | Customer, Discount, LoyaltyCard |
| MaintenanceRecord | Запись об обслуживании предмета механиком, дата следующего ТО | 5 | 2 | Mechanic, RentalItem |
| MaintenanceScheduler | Планировщик обслуживания: проведение ТО, просроченные записи, затраты | 2 | 3 | MaintenanceRecord, Mechanic, RentalItem |
| Manager (extends Employee) | Менеджер: лимит одобрения, утверждение возвратов средств | 1 | 2 | - |
| Mechanic (extends Employee) | Механик, обслуживающий предметы проката | 1 | 1 | - |
| Notification | Уведомление клиенту с текстом и датой | 3 | 2 | Customer |
| NotificationService | Рассылка уведомлений и напоминаний о просрочке | 1 | 3 | Customer, Notification, RentalContract |
| Payment | Платёж клиента картой и его статус | 5 | 3 | Card, Customer |
| PaymentProcessor | Обработка платежей: оплата, квитанции, возвраты, общая выручка | 2 | 4 | Card, Cashier, Customer, Manager, Payment, Receipt, Refund |
| PowerTool (extends RentalItem) | Электроинструмент: мощность, нужен ли инструктаж | 2 | 2 | - |
| PricingEngine | Расчёт стоимости аренды с тарифом, налогом, страховкой и скидкой | 3 | 2 | Discount, Insurance, Tariff, Tax |
| Promotion | Акция со скидкой на период | 4 | 2 | Discount |
| Receipt | Квитанция об оплате | 2 | 2 | Payment |
| Refund | Возврат средств с одобрением менеджера | 4 | 2 | Manager, Payment |
| RentalContract | Договор аренды: клиент, предмет, сроки, цена, залог, закрытие | 8 | 6 | Customer, Deposit, Discount, PricingEngine, RentalItem |
| RentalItem | Базовый класс предмета проката: категория, состояние, доступность | 5 | 4 | Category, ItemCondition |
| RentalService | Главный сервис: проверка допуска, выдача и приём предметов | 4 | 5 | AuditLog, Customer, CustomerRegistry, Deposit, Inventory, PricingEngine, RentalContract, RentalItem, ReturnRecord |
| Report | Отчёт: заголовок, строки, текстовый вывод | 3 | 2 | - |
| ReportGenerator | Генератор отчётов по выручке и просрочкам | 1 | 3 | RentalService, Report |
| Reservation | Бронирование предмета на период, подтверждение, отмена, пересечения | 6 | 4 | Customer, RentalItem |
| ReservationManager | Управление бронированиями: создание, отмена, поиск по клиенту | 2 | 4 | Customer, Inventory, Reservation |
| ReturnRecord | Запись о возврате: опоздание и повреждение | 3 | 3 | RentalContract |
| Review | Отзыв клиента о предмете с оценкой | 4 | 2 | Customer, RentalItem |
| Shift | Рабочая смена сотрудника, переработки и оплата | 3 | 2 | Employee |
| StorageLocation | Место хранения с ограниченной вместимостью | 3 | 3 | RentalItem |
| Supplier | Поставщик аксессуаров с контактами | 3 | 2 | Accessory, ContactInfo |
| Tariff | Тариф категории: стоимость и надбавка за сверхурочное время | 3 | 2 | Category |
| Tax | Налог: расчёт суммы и цены с налогом | 2 | 2 | - |
| Vehicle (extends RentalItem) | Базовый транспорт: номер, пробег, топливо, потребность в ТО | 4 | 5 | - |
| Waitlist | Очередь ожидания клиентов на занятый предмет | 2 | 3 | Customer, RentalItem |

## Field and method names per class

- **Accessory**: fields: name, price, stock; methods: reserve, restock
- **Address**: fields: street, city, postal_code; methods: is_valid, full_address, same_city
- **AuditLog**: fields: entries; methods: record, count, entries_containing
- **Bicycle**: fields: frame_size, gears; methods: suits_height, is_multi_speed
- **Blacklist**: fields: reasons; methods: add, remove, is_listed, reason_for
- **Branch**: fields: name, address, inventory, staff; methods: hire, dismiss, total_payroll, staff_names
- **CampingGear**: fields: capacity_persons, weight_kg; methods: fits_group, weight_per_person
- **Car**: fields: seats, automatic; methods: fits_passengers, transmission
- **Card**: fields: number, holder, balance, expiry_date; methods: masked_number, charge, top_up, is_expired
- **Cashier**: fields: processed_payments; methods: register_payment
- **Category**: fields: name, daily_rate, requires_license; methods: weekly_rate, deposit
- **ContactInfo**: fields: email, phone; methods: is_email_valid, is_phone_valid, masked_phone
- **Coupon**: fields: code, discount, expiry_date, used; methods: is_valid, redeem
- **Customer**: fields: customer_id, name, birth_date, contact, address, license, blacklisted; methods: age, is_adult, has_valid_license, validate, update_contact, relocate
- **CustomerRegistry**: fields: blacklist, customers; methods: register, find, remove, ensure_allowed
- **DamageAssessor**: fields: manager, reports; methods: assess, settle, major_reports
- **DamageReport**: fields: report_id, item, customer, description, cost; methods: is_major, apply_to_deposit
- **Deposit**: fields: customer, amount, held, forfeited; methods: hold, forfeit, release
- **Discount**: fields: name, percent, min_days; methods: applies_to, apply
- **DriverLicense**: fields: number, holder_name, expiry_date, category; methods: is_expired, days_until_expiry, allows, is_number_valid
- **Employee**: fields: employee_id, name, position, salary; methods: raise_salary, monthly_pay
- **Insurance**: fields: plan_name, daily_cost, coverage_limit; methods: premium, covers, payout
- **Inventory**: fields: location, items; methods: add_item, find, remove_item, available_items, by_category
- **Invoice**: fields: invoice_id, customer, tax, lines; methods: add_line, subtotal, total, describe
- **InvoiceLine**: fields: description, unit_price, quantity; methods: total
- **ItemCondition**: fields: score, notes; methods: degrade, repair, is_acceptable
- **LateFee**: fields: category, multiplier, grace_days; methods: chargeable_days, calculate
- **LoyaltyCard**: fields: card_id, owner, points, tier; methods: add_points, compute_tier, redeem_points, tier_discount
- **LoyaltyService**: fields: cards; methods: enroll, award, discount_for
- **MaintenanceRecord**: fields: record_id, item, mechanic, performed_on, cost; methods: next_service_date, is_due
- **MaintenanceScheduler**: fields: mechanic, records; methods: service, due_records, total_cost
- **Manager**: fields: approval_limit; methods: can_approve, approve_refund
- **Mechanic**: fields: serviced_items; methods: register_service
- **Notification**: fields: recipient, message, created_on; methods: formatted, is_for
- **NotificationService**: fields: sent; methods: notify, notifications_for, remind_overdue
- **Payment**: fields: payment_id, customer, card, amount, status; methods: execute, is_completed, mark_refunded
- **PaymentProcessor**: fields: cashier, payments; methods: pay, issue_receipt, refund, total_collected
- **PowerTool**: fields: power_watts, needs_training; methods: requires_instruction, power_class
- **PricingEngine**: fields: tariff, tax, insurance; methods: base_price, quote
- **Promotion**: fields: title, discount, start_date, end_date; methods: is_active, remaining_days
- **Receipt**: fields: payment, issued_on; methods: text, is_paid
- **Refund**: fields: refund_id, payment, amount, approver; methods: is_approved, process
- **RentalContract**: fields: contract_id, customer, item, start_date, due_date, pricing, deposit, returned_on; methods: rental_days, total_price, is_active, days_late, is_overdue, close
- **RentalItem**: fields: item_id, name, category, condition, available; methods: is_rentable, mark_rented, mark_returned, daily_rate
- **RentalService**: fields: registry, inventory, audit, contracts; methods: active_contracts, find_contract, check_eligibility, rent, give_back
- **Report**: fields: title, generated_on, lines; methods: add_line, render
- **ReportGenerator**: fields: service; methods: revenue_report, overdue_report, total_revenue
- **Reservation**: fields: reservation_id, customer, item, start_date, end_date, status; methods: duration_days, confirm, cancel, overlaps
- **ReservationManager**: fields: inventory, reservations; methods: reserve, active_reservations, cancel, reservations_of
- **ReturnRecord**: fields: contract, returned_on, condition_score; methods: days_late, is_late, is_damaged
- **Review**: fields: customer, item, rating, comment; methods: is_valid, is_positive
- **Shift**: fields: employee, work_date, hours; methods: overtime_hours, pay
- **StorageLocation**: fields: name, capacity, stored; methods: free_space, store, retrieve
- **Supplier**: fields: name, contact, delivered; methods: deliver, delivered_names
- **Tariff**: fields: name, category, overtime_multiplier; methods: cost_for, overtime_rate
- **Tax**: fields: name, rate; methods: tax_for, with_tax
- **Vehicle**: fields: plate, mileage, fuel_level, last_service_mileage; methods: drive, refuel, is_fuel_low, needs_service, record_service
- **Waitlist**: fields: item, queue; methods: join, position, next_customer

## Exceptions (12 custom + base class)

- `RentalException` - Base class of all rental errors
- `InvalidCustomerDataException` - Customer data failed validation
- `CustomerNotFoundException` - Customer is not registered
- `BlacklistedCustomerException` - Customer is blacklisted
- `InvalidLicenseException` - Driver license missing, expired or wrong category
- `ItemNotFoundException` - Item is not in the inventory
- `ItemNotAvailableException` - Item is rented, broken, out of stock or storage is full
- `InvalidRentalPeriodException` - Rental dates out of limits
- `RentalLimitExceededException` - Too many active rentals
- `ReservationException` - Reservation cannot be created or changed
- `InsufficientFundsException` - Not enough money or loyalty points
- `InvalidCouponException` - Coupon expired or already used
- `ContractException` - Contract or refund state forbids the operation

## Statistics

| Metric | Value |
|---|---|
| Classes | 58 (+13 exception classes) |
| Fields | 176 |
| Behaviors (methods) | 167 |
| Associations | 90 |
| Exceptions | 12 (+ base) |
