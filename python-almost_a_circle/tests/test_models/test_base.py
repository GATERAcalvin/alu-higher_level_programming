#!/usr/bin/python3
"""Unittests for the Base class."""
import os
import unittest
from models.base import Base
from models.rectangle import Rectangle
from models.square import Square


class TestBase(unittest.TestCase):
    """Test cases for Base."""

    def setUp(self):
        Base._Base__nb_objects = 0

    def tearDown(self):
        for name in ("Base.json", "Rectangle.json", "Square.json"):
            if os.path.exists(name):
                os.remove(name)

    def test_auto_ids(self):
        self.assertEqual(Base().id, 1)
        self.assertEqual(Base().id, 2)
        self.assertEqual(Base().id, 3)

    def test_given_id(self):
        self.assertEqual(Base(12).id, 12)

    def test_given_id_does_not_count(self):
        Base()
        Base(12)
        self.assertEqual(Base().id, 2)

    def test_negative_and_zero_id(self):
        self.assertEqual(Base(-4).id, -4)
        self.assertEqual(Base(0).id, 0)

    def test_string_id(self):
        self.assertEqual(Base("abc").id, "abc")

    def test_none_id(self):
        self.assertEqual(Base(None).id, 1)

    def test_id_is_public(self):
        b = Base()
        b.id = 99
        self.assertEqual(b.id, 99)

    def test_private_counter(self):
        self.assertEqual(Base._Base__nb_objects, 0)
        Base()
        self.assertEqual(Base._Base__nb_objects, 1)

    def test_subclass_shares_counter(self):
        self.assertEqual(Rectangle(1, 1).id, 1)
        self.assertEqual(Square(1).id, 2)
        self.assertEqual(Base().id, 3)

    def test_too_many_args(self):
        with self.assertRaises(TypeError):
            Base(1, 2)

    def test_to_json_string_none(self):
        self.assertEqual(Base.to_json_string(None), "[]")

    def test_to_json_string_empty(self):
        self.assertEqual(Base.to_json_string([]), "[]")

    def test_to_json_string_one(self):
        s = Base.to_json_string([{"id": 1}])
        self.assertEqual(s, '[{"id": 1}]')
        self.assertIsInstance(s, str)

    def test_to_json_string_two(self):
        s = Base.to_json_string([{"id": 1}, {"id": 2}])
        self.assertEqual(s, '[{"id": 1}, {"id": 2}]')

    def test_to_json_string_rectangle(self):
        d = Rectangle(10, 7, 2, 8, 1).to_dictionary()
        self.assertEqual(Base.from_json_string(Base.to_json_string([d])), [d])

    def test_to_json_string_no_arg(self):
        with self.assertRaises(TypeError):
            Base.to_json_string()

    def test_from_json_string_none(self):
        self.assertEqual(Base.from_json_string(None), [])

    def test_from_json_string_empty(self):
        self.assertEqual(Base.from_json_string(""), [])

    def test_from_json_string_list(self):
        self.assertEqual(Base.from_json_string('[{"id": 89}]'), [{"id": 89}])

    def test_from_json_string_type(self):
        self.assertIsInstance(Base.from_json_string('[{"id": 1}]'), list)

    def test_from_json_string_two(self):
        s = '[{"id": 1, "width": 2}, {"id": 3, "width": 4}]'
        self.assertEqual(len(Base.from_json_string(s)), 2)

    def test_from_json_string_no_arg(self):
        with self.assertRaises(TypeError):
            Base.from_json_string()

    def test_save_to_file_rectangles(self):
        r1 = Rectangle(10, 7, 2, 8, 1)
        r2 = Rectangle(2, 4, 0, 0, 2)
        Rectangle.save_to_file([r1, r2])
        with open("Rectangle.json") as f:
            data = Base.from_json_string(f.read())
        self.assertEqual(data, [r1.to_dictionary(), r2.to_dictionary()])

    def test_save_to_file_squares(self):
        s = Square(5, 1, 2, 3)
        Square.save_to_file([s])
        with open("Square.json") as f:
            self.assertEqual(Base.from_json_string(f.read()),
                             [s.to_dictionary()])

    def test_save_to_file_none(self):
        Rectangle.save_to_file(None)
        with open("Rectangle.json") as f:
            self.assertEqual(f.read(), "[]")

    def test_save_to_file_empty(self):
        Square.save_to_file([])
        with open("Square.json") as f:
            self.assertEqual(f.read(), "[]")

    def test_save_to_file_overwrites(self):
        Rectangle.save_to_file([Rectangle(1, 1, 0, 0, 1)])
        Rectangle.save_to_file([Rectangle(2, 2, 0, 0, 2)])
        with open("Rectangle.json") as f:
            self.assertEqual(len(Base.from_json_string(f.read())), 1)

    def test_save_to_file_no_arg(self):
        with self.assertRaises(TypeError):
            Rectangle.save_to_file()

    def test_create_rectangle(self):
        r1 = Rectangle(3, 5, 1, 0, 7)
        r2 = Rectangle.create(**r1.to_dictionary())
        self.assertEqual(str(r1), str(r2))
        self.assertIsNot(r1, r2)
        self.assertNotEqual(r1, r2)

    def test_create_square(self):
        s1 = Square(3, 1, 2, 7)
        s2 = Square.create(**s1.to_dictionary())
        self.assertEqual(str(s1), str(s2))
        self.assertIsNot(s1, s2)

    def test_create_partial(self):
        r = Rectangle.create(id=5, width=4, height=2)
        self.assertEqual(str(r), "[Rectangle] (5) 0/0 - 4/2")

    def test_load_from_file_missing(self):
        self.assertEqual(Rectangle.load_from_file(), [])
        self.assertEqual(Square.load_from_file(), [])

    def test_load_from_file_rectangles(self):
        r1 = Rectangle(10, 7, 2, 8, 1)
        r2 = Rectangle(2, 4, 0, 0, 2)
        Rectangle.save_to_file([r1, r2])
        out = Rectangle.load_from_file()
        self.assertEqual([str(r) for r in out], [str(r1), str(r2)])
        self.assertIsInstance(out[0], Rectangle)
        self.assertIsNot(out[0], r1)

    def test_load_from_file_squares(self):
        s1 = Square(5, 0, 0, 1)
        s2 = Square(7, 9, 1, 2)
        Square.save_to_file([s1, s2])
        out = Square.load_from_file()
        self.assertEqual([str(s) for s in out], [str(s1), str(s2)])
        self.assertIsInstance(out[1], Square)

    def test_load_from_file_empty_list(self):
        Rectangle.save_to_file([])
        self.assertEqual(Rectangle.load_from_file(), [])


if __name__ == "__main__":
    unittest.main()
