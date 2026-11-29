#!/usr/bin/python3
"""Unittests for the Square class."""
import io
import os
import unittest
from contextlib import redirect_stdout
from models.base import Base
from models.rectangle import Rectangle
from models.square import Square


class TestSquare(unittest.TestCase):
    """Test cases for Square."""

    def setUp(self):
        Base._Base__nb_objects = 0

    def tearDown(self):
        for name in ("Rectangle.json", "Square.json"):
            if os.path.exists(name):
                os.remove(name)

    def test_save_to_file_none(self):
        Square.save_to_file(None)
        with open("Square.json") as f:
            self.assertEqual(f.read(), "[]")

    def test_save_to_file_empty(self):
        Square.save_to_file([])
        with open("Square.json") as f:
            self.assertEqual(f.read(), "[]")

    def test_save_to_file_one(self):
        s = Square(5, 1, 2, 3)
        Square.save_to_file([s])
        with open("Square.json") as f:
            self.assertEqual(Square.from_json_string(f.read()),
                             [s.to_dictionary()])

    def test_save_to_file_two(self):
        Square.save_to_file([Square(1, 0, 0, 1), Square(2, 0, 0, 2)])
        with open("Square.json") as f:
            self.assertEqual(len(Square.from_json_string(f.read())), 2)

    def test_save_to_file_overwrite(self):
        Square.save_to_file([Square(1, 0, 0, 1), Square(2, 0, 0, 2)])
        Square.save_to_file([Square(3, 0, 0, 3)])
        with open("Square.json") as f:
            self.assertEqual(len(Square.from_json_string(f.read())), 1)

    def test_save_to_file_no_arg(self):
        with self.assertRaises(TypeError):
            Square.save_to_file()

    def test_to_json_string(self):
        self.assertEqual(Square.to_json_string(None), "[]")
        self.assertEqual(Square.to_json_string([]), "[]")
        d = Square(1, 0, 0, 1).to_dictionary()
        self.assertEqual(Square.from_json_string(
            Square.to_json_string([d])), [d])

    def test_from_json_string(self):
        self.assertEqual(Square.from_json_string(None), [])
        self.assertEqual(Square.from_json_string(""), [])
        self.assertEqual(Square.from_json_string('[{"id": 1}]'),
                         [{"id": 1}])

    def test_create(self):
        s1 = Square(3, 1, 2, 7)
        s2 = Square.create(**s1.to_dictionary())
        self.assertEqual(str(s1), str(s2))
        self.assertIsNot(s1, s2)
        self.assertNotEqual(s1, s2)

    def test_create_partial(self):
        self.assertEqual(str(Square.create(id=4, size=2)),
                         "[Square] (4) 0/0 - 2")

    def test_load_from_file_missing(self):
        self.assertEqual(Square.load_from_file(), [])

    def test_load_from_file(self):
        s1 = Square(5, 0, 0, 1)
        s2 = Square(7, 9, 1, 2)
        Square.save_to_file([s1, s2])
        out = Square.load_from_file()
        self.assertEqual([str(s) for s in out], [str(s1), str(s2)])
        self.assertIsInstance(out[0], Square)
        self.assertIsNot(out[0], s1)

    def test_load_from_file_empty(self):
        Square.save_to_file(None)
        self.assertEqual(Square.load_from_file(), [])

    def test_inheritance(self):
        s = Square(1)
        self.assertIsInstance(s, Rectangle)
        self.assertIsInstance(s, Base)

    def test_ids(self):
        self.assertEqual(Square(5).id, 1)
        self.assertEqual(Square(2, 2).id, 2)
        self.assertEqual(Square(3, 1, 3).id, 3)
        self.assertEqual(Square(3, 1, 3, 40).id, 40)

    def test_attributes(self):
        s = Square(5, 1, 2, 9)
        self.assertEqual((s.size, s.width, s.height, s.x, s.y, s.id),
                         (5, 5, 5, 1, 2, 9))

    def test_no_new_attributes(self):
        s = Square(5)
        self.assertEqual(sorted(vars(s)),
                         ["_Rectangle__height", "_Rectangle__width",
                          "_Rectangle__x", "_Rectangle__y", "id"])

    def test_missing_size(self):
        with self.assertRaises(TypeError):
            Square()

    def test_size_type(self):
        for bad in ("9", 2.5, None, [1], {}, True):
            with self.assertRaisesRegex(TypeError,
                                        "^width must be an integer$"):
                Square(bad)

    def test_size_value(self):
        for bad in (0, -1):
            with self.assertRaisesRegex(ValueError, "^width must be > 0$"):
                Square(bad)

    def test_x_y_validation(self):
        with self.assertRaisesRegex(TypeError, "x must be an integer"):
            Square(1, "a")
        with self.assertRaisesRegex(TypeError, "y must be an integer"):
            Square(1, 0, "a")
        with self.assertRaisesRegex(ValueError, "x must be >= 0"):
            Square(1, -1)
        with self.assertRaisesRegex(ValueError, "y must be >= 0"):
            Square(1, 0, -1)

    def test_str(self):
        self.assertEqual(str(Square(5)), "[Square] (1) 0/0 - 5")
        self.assertEqual(str(Square(2, 2)), "[Square] (2) 2/0 - 2")
        self.assertEqual(str(Square(3, 1, 3)), "[Square] (3) 1/3 - 3")

    def test_area(self):
        self.assertEqual(Square(5).area(), 25)
        self.assertEqual(Square(2, 2).area(), 4)

    def test_display(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            Square(3, 1, 3).display()
        self.assertEqual(buf.getvalue(), "\n\n\n ###\n ###\n ###\n")

    def test_display_plain(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            Square(2).display()
        self.assertEqual(buf.getvalue(), "##\n##\n")

    def test_size_getter_setter(self):
        s = Square(5)
        self.assertEqual(s.size, 5)
        s.size = 10
        self.assertEqual(str(s), "[Square] (1) 0/0 - 10")
        self.assertEqual((s.width, s.height), (10, 10))

    def test_size_setter_errors(self):
        s = Square(5)
        with self.assertRaisesRegex(TypeError, "^width must be an integer$"):
            s.size = "9"
        with self.assertRaisesRegex(ValueError, "^width must be > 0$"):
            s.size = 0
        self.assertEqual(s.size, 5)

    def test_update_args(self):
        s = Square(5)
        s.update(10)
        self.assertEqual(str(s), "[Square] (10) 0/0 - 5")
        s.update(1, 2)
        self.assertEqual(str(s), "[Square] (1) 0/0 - 2")
        s.update(1, 2, 3)
        self.assertEqual(str(s), "[Square] (1) 3/0 - 2")
        s.update(1, 2, 3, 4)
        self.assertEqual(str(s), "[Square] (1) 3/4 - 2")

    def test_update_extra_args(self):
        s = Square(5)
        s.update(1, 2, 3, 4, 5, 6)
        self.assertEqual(str(s), "[Square] (1) 3/4 - 2")

    def test_update_kwargs(self):
        s = Square(5, 0, 0, 1)
        s.update(x=12)
        self.assertEqual(str(s), "[Square] (1) 12/0 - 5")
        s.update(size=7, y=1)
        self.assertEqual(str(s), "[Square] (1) 12/1 - 7")
        s.update(size=7, id=89, y=1)
        self.assertEqual(str(s), "[Square] (89) 12/1 - 7")

    def test_update_args_beat_kwargs(self):
        s = Square(5, 0, 0, 1)
        s.update(3, size=9)
        self.assertEqual(s.id, 3)
        self.assertEqual(s.size, 5)

    def test_update_unknown_kwarg(self):
        s = Square(5)
        s.update(foo=1)
        self.assertFalse(hasattr(s, "foo"))

    def test_update_validation(self):
        s = Square(5)
        with self.assertRaises(TypeError):
            s.update(1, "a")
        with self.assertRaises(ValueError):
            s.update(1, -2)
        with self.assertRaises(ValueError):
            s.update(1, 2, -3)

    def test_to_dictionary(self):
        d = Square(10, 2, 1, 1).to_dictionary()
        self.assertEqual(d, {"id": 1, "x": 2, "size": 10, "y": 1})
        self.assertIsInstance(d, dict)

    def test_dictionary_round_trip(self):
        s1 = Square(10, 2, 1, 1)
        s2 = Square(1, 1)
        s2.update(**s1.to_dictionary())
        self.assertEqual(str(s1), str(s2))
        self.assertIsNot(s1, s2)

    def test_to_dictionary_arg(self):
        with self.assertRaises(TypeError):
            Square(1).to_dictionary(1)


if __name__ == "__main__":
    unittest.main()
