"""
Лабораторна робота 1.3 — Дослідження нелінійних структур даних (Бінарне дерево)
Варіант 11:
  Поля класу «Студент»: Прізвище, курс, студентський квиток, середній бал, громадянство
  Обхід дерева: Послідовний (In-order: лівий → корінь → правий)
  Критерій пошуку/видалення: Іноземні студенти 1-го курсу, які вчаться на «відмінно» (≥4.5)
"""

from __future__ import annotations
from collections import deque


# ══════════════════════════════════════════════════════════
# Клас Студент
# ══════════════════════════════════════════════════════════

class Student:
    def __init__(self, surname: str, course: int, ticket: int,
                 avg_grade: float, citizenship: str):
        self.surname    = surname
        self.course     = course
        self.ticket     = ticket       # ключ BST — унікальний
        self.avg_grade  = avg_grade
        self.citizenship = citizenship

    def __str__(self):
        cit_mark = "🌍" if self.citizenship.lower() != "україна" else "🇺🇦"
        return (f"  {self.ticket:<8} | {self.surname:<18} | курс {self.course}"
                f" | GPA {self.avg_grade:.1f} | {self.citizenship} {cit_mark}")

    @staticmethod
    def header():
        return (f"  {'Квиток':<8} | {'Прізвище':<18} | {'Курс':<6}"
                f" | {'GPA':<6} | Громадянство")


# ══════════════════════════════════════════════════════════
# Вузол та Бінарне дерево
# ══════════════════════════════════════════════════════════

class BSTNode:
    def __init__(self, student: Student):
        self.student: Student    = student
        self.left:   BSTNode | None = None
        self.right:  BSTNode | None = None


class BST:
    """Бінарне дерево пошуку (ключ — номер студентського квитка)."""

    def __init__(self):
        self.root: BSTNode | None = None

    # ── вставка ────────────────────────────────────────────
    def insert(self, student: Student) -> bool:
        if self.root is None:
            self.root = BSTNode(student)
            return True
        return self._insert(self.root, student)

    def _insert(self, node: BSTNode, student: Student) -> bool:
        if student.ticket == node.student.ticket:
            print(f"  [!] Студент з квитком {student.ticket} вже існує — пропускаємо")
            return False
        if student.ticket < node.student.ticket:
            if node.left is None:
                node.left = BSTNode(student)
                return True
            return self._insert(node.left, student)
        else:
            if node.right is None:
                node.right = BSTNode(student)
                return True
            return self._insert(node.right, student)

    # ── обхід: послідовний (in-order) ─────────────────────
    def inorder(self) -> list[Student]:
        result = []
        self._inorder(self.root, result)
        return result

    def _inorder(self, node: BSTNode | None, result: list):
        if node is None:
            return
        self._inorder(node.left, result)
        result.append(node.student)
        self._inorder(node.right, result)

    # ── виведення таблицею (послідовний обхід) ─────────────
    def display(self):
        students = self.inorder()
        if not students:
            print("  [Дерево порожнє]")
            return
        print(f"\n  {Student.header()}")
        print("  " + "-" * 72)
        for s in students:
            print(s)
        print(f"  Всього: {len(students)} вузлів")

    # ── пошук за критерієм ─────────────────────────────────
    def search_foreign_excellent_1st(self) -> list[Student]:
        """Критерій: іноземні студенти 1-го курсу з GPA ≥ 4.5."""
        result = []
        self._search_all(self.root, result)
        return result

    def _search_all(self, node: BSTNode | None, result: list):
        if node is None:
            return
        s = node.student
        if s.course == 1 and s.avg_grade >= 4.5 and s.citizenship.lower() != "україна":
            result.append(s)
        self._search_all(node.left, result)
        self._search_all(node.right, result)

    # ── видалення за критерієм ─────────────────────────────
    def delete_by_criterion(self) -> int:
        """Видалити вузли: іноземні студенти 1-го курсу з GPA ≥ 4.5."""
        targets = self.search_foreign_excellent_1st()
        count = 0
        for s in targets:
            self.root = self._delete_node(self.root, s.ticket)
            count += 1
        return count

    def _delete_node(self, node: BSTNode | None, ticket: int) -> BSTNode | None:
        if node is None:
            return None
        if ticket < node.student.ticket:
            node.left = self._delete_node(node.left, ticket)
        elif ticket > node.student.ticket:
            node.right = self._delete_node(node.right, ticket)
        else:
            # Знайшли — три випадки
            if node.left is None:
                return node.right
            if node.right is None:
                return node.left
            # Два дочірні: знаходимо in-order successor (мінімум у правому піддереві)
            successor = self._min_node(node.right)
            node.student = successor.student
            node.right = self._delete_node(node.right, successor.student.ticket)
        return node

    def _min_node(self, node: BSTNode) -> BSTNode:
        cur = node
        while cur.left:
            cur = cur.left
        return cur


# ══════════════════════════════════════════════════════════
# Тестові дані
# ══════════════════════════════════════════════════════════

STUDENTS = [
    Student("Іваненко",   1, 1042, 4.8, "Нігерія"),
    Student("Петренко",   2, 1015, 3.9, "Україна"),
    Student("Сміт",       1, 1067, 4.9, "США"),
    Student("Ковальчук",  3, 1008, 4.2, "Україна"),
    Student("Лі Вей",     1, 1033, 4.6, "Китай"),
    Student("Мороз",      2, 1055, 3.5, "Україна"),
    Student("Ахмед",      1, 1021, 4.0, "Єгипет"),
    Student("Шевченко",   4, 1070, 4.7, "Україна"),
    Student("Браун",      1, 1048, 4.5, "Велика Британія"),
    Student("Гнатюк",     3, 1003, 3.8, "Україна"),
    Student("Амару",      1, 1062, 4.8, "Ефіопія"),
    Student("Коваленко",  2, 1029, 4.1, "Україна"),
    Student("Тан Мін",    1, 1037, 3.7, "В'єтнам"),
    Student("Дорошенко",  5, 1010, 4.9, "Україна"),
    Student("Ібрагім",    1, 1058, 4.6, "Судан"),
]


def separator(title: str):
    print("\n" + "═" * 70)
    print(f"  {title}")
    print("═" * 70)


def demo_level1():
    separator("РІВЕНЬ 1 — Побудова BST та послідовний обхід")
    bst = BST()

    print("\n  Вставляємо студентів:")
    for s in STUDENTS:
        ok = bst.insert(s)
        if ok:
            print(f"  insert({s.ticket}, '{s.surname}') → OK")

    print("\n  Вміст дерева (послідовний обхід — за зростанням квитка):")
    bst.display()

    return bst


def demo_level2(bst: BST):
    separator("РІВЕНЬ 2 — Пошук за критерієм")
    print("\n  Критерій: іноземні студенти 1-го курсу з GPA ≥ 4.5")

    found = bst.search_foreign_excellent_1st()
    if found:
        print(f"\n  Знайдено {len(found)} вузлів:")
        print(f"  {Student.header()}")
        print("  " + "-" * 72)
        for s in found:
            print(s)
    else:
        print("  [!] Вузлів за критерієм не знайдено")

    print("\n  Дерево (послідовний обхід):")
    bst.display()


def demo_level3():
    separator("РІВЕНЬ 3 — Видалення вузлів за критерієм")

    # Будуємо свіже дерево для демонстрації
    bst = BST()
    for s in STUDENTS:
        bst.insert(s)

    print("\n  Дерево ДО видалення:")
    bst.display()

    targets = bst.search_foreign_excellent_1st()
    print(f"\n  Видаляємо {len(targets)} вузол(ів): іноземні студенти 1-го курсу, GPA ≥ 4.5")
    for t in targets:
        print(f"  → '{t.surname}' (квиток {t.ticket})")

    removed = bst.delete_by_criterion()
    print(f"\n  Видалено: {removed} вузлів")

    print("\n  Дерево ПІСЛЯ видалення:")
    bst.display()


if __name__ == "__main__":
    print("╔══════════════════════════════════════════════════════════════════╗")
    print("║  Лабораторна робота 1.3 — Бінарне дерево  |  Варіант 11         ║")
    print("╚══════════════════════════════════════════════════════════════════╝")

    bst = demo_level1()
    demo_level2(bst)
    demo_level3()

    print("\n" + "═" * 70)
    print("  Виконання завершено.")
    print("═" * 70)
