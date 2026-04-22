# masalalarr

Design Pattern (qiyin daraja)

Masala:
Singleton pattern yozish

DatabaseConnection class
Faqat bitta instance yaratilishi kerak

Talab:

Private constructor
Static instance
Thread-safe variant yozish
5. Interface + Multiple Implementation (murakkab)

Masala:
“To‘lov tizimi”

Payment interface:
pay(amount)

Implementatsiyalar:

CreditCardPayment
PayPalPayment
CryptoPayment

Talab:

Har biri turli logika bilan ishlasin
Runtime’da foydalanuvchi tanlay olsin
6. Real-life Complex System (eng qiyin)

Masala:
“Online Shop” mini tizimi

Classlar:

User
Product
Cart
Order

Talab:

User cartga mahsulot qo‘shadi
Order yaratiladi
Polimorfizm ishlatib turli to‘lov usullari qo‘shilsin
Discount system qo‘shing (inheritance orqali)
