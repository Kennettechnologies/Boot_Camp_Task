Here is your **ready-to-push `README.md`** content:

---

# 📚 Smart Library System

A Pythonic Smart Library System built using advanced Python concepts including:

* Object-Oriented Programming (OOP)
* Magic (Dunder) Methods
* Decorators
* Closures
* Duck Typing
* Python Packaging Structure
* Method Resolution Order (MRO) Analysis using C3 Linearization

This project was developed as part of the Bootcamp Milestone Task.

---

# 🚀 Project Structure

```
library_system/
│
├── __init__.py
├── core.py
├── utils.py
└── __main__.py
```

### File Responsibilities

* **core.py** → Contains `Book` and `Library` classes
* **utils.py** → Contains decorators and closures
* ****init**.py** → Exposes main classes and utilities
* ****main**.py** → Demonstration entry point

---

# 🧠 Part 1: Core Concepts (OOP & Magic Methods)

## ✅ Book Class

Implements the following magic methods:

* `__str__` → User-friendly representation

  ```
  "1984 by George Orwell"
  ```

* `__len__` → Returns number of pages

  ```python
  len(book)
  ```

* `__eq__` → Two books are equal if:

  * Same title
  * Same author

---

## ✅ Library Class

Implements container behavior:

* `__getitem__` → Makes the library iterable
* `__len__` → Returns total number of books

This allows:

```python
for book in library:
    print(book)
```

---

# ⚙️ Part 2: Advanced Logic (Decorators & Closures)

## 🔎 Logging Decorator – `@track_access`

Logs:

* Method name
* Arguments
* Timestamp (ISO format)

Applied to:

* `borrow_book`
* `return_book`

Example log:

```
[LOG] 2026-02-25T14:22:31 - Called borrow_book with args=('1984',)
```

---

## 🔐 Permission Control – `permission_check(required_role)`

A closure that returns a decorator.

Used to restrict methods like:

```python
@permission_check("Admin")
def add_book(...)
```

Only users with `user_role="Admin"` can execute the method.

If not:

```
PermissionError: Access denied. Required role: Admin
```

---

# 🦆 Part 3: Duck Typing Test

The function:

```python
def borrow_item(item):
    print(item.title)
```

Does NOT check type.

It works with ANY object that has a `.title` attribute.

Example:

```python
class Magazine:
    def __init__(self, title):
        self.title = title

mag = Magazine("Tech Monthly")
borrow_item(mag)
```

✔ No inheritance required
✔ No type checking
✔ Pure Pythonic duck typing

"If it walks like a duck and quacks like a duck, it's a duck."

---

# 🧩 MRO Analysis (C3 Linearization)

If we define:

```python
class Software:
    pass

class DigitalBook(Book, Software):
    pass
```

### Method Resolution Order (MRO)

Python uses the **C3 Linearization Algorithm**.

The MRO would be:

```
DigitalBook
→ Book
→ Software
→ object
```

You can verify with:

```python
print(DigitalBook.__mro__)
```

---

## 🔍 Why This Order?

C3 Linearization guarantees:

1. **Left-to-right priority**
2. **Monotonicity**
3. **Consistent resolution in multiple inheritance**

If both `Book` and `Software` define the same method (e.g., `open()`), Python will resolve it in this order:

```
DigitalBook → Book → Software → object
```

This prevents ambiguity and ensures predictable behavior.

---

# ▶️ How to Run the Project

From the root directory:

```bash
python -m library_system
```

This runs the demonstration in `__main__.py`.

---

# 🧪 Example Features Demonstrated

* Adding books (Admin only)
* Borrowing books (logged)
* Returning books (logged)
* Iterating through library
* Comparing books
* Using `len(book)`
* Duck typing example

---

# 🛠 Technologies Used

* Python 3.x
* Standard Library Only (No external database)
* PEP 8 compliant structure

---

# 📌 Key Python Concepts Demonstrated

| Concept        | Implementation                                |
| -------------- | --------------------------------------------- |
| OOP            | `Book`, `Library` classes                     |
| Dunder Methods | `__str__`, `__len__`, `__eq__`, `__getitem__` |
| Decorators     | `@track_access`                               |
| Closures       | `permission_check(required_role)`             |
| Packaging      | Modular folder structure                      |
| Duck Typing    | `borrow_item()`                               |
| MRO            | C3 Linearization explanation                  |

---

# 👨‍💻 Author

Developed as part of the Bootcamp Milestone – *The Pythonic Task*.
