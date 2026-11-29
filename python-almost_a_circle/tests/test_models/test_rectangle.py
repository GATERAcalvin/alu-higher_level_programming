#!/usr/bin/python3
"""Unittests for the Rectangle class."""
import io
import os
import unittest
from contextlib import redirect_stdout
from models.base import Base
from models.rectangle import Rectangle


def shown(rect):
    """Return what rect.display() prints."""
    buf = io.StringIO()
    with redirect_stdout(buf):
        rect.display()
    return buf.getvalue()


class TestRectangle(unittest.TestCase):
    """Test cases for Rectangle."""

    def setUp(self):
        Base._Base__nb_objects = 0

    def tearDown(self):
        for name in ("Rectangle.json", "Rectangle.json"):
            if os.path.exists(name):
                os.remove(name)

    def test_save_to_file_none(self):
        Rectangle.save_to_file(None)
        with open("Rectangle.json") as f:
            self.assertEqual(f.read(), "[]")

    def test_save_to_file_empty(self):
        Rectangle.save_to_file([])
        with open("Rectangle.json") as f:
            self.assertEqual(f.read(), "[]")

    def test_save_to_file_one(self):
        s = Rectangle(5, 4, 1, 2, 3)
        Rectangle.save_to_file([s])
        with open("Rectangle.json") as f:
            self.assertEqual(Rectangle.from_json_string(f.read()),
                             [s.to_dictionary()])

    def test_save_to_file_two(self):
        Rectangle.save_to_file([Rectangle(1, 1, 0, 0, 1),
                                Rectangle(2, 2, 0, 0, 2)])
        with open("Rectangle.json") as f:
            self.assertEqual(len(Rectangle.from_json_string(f.read())), 2)

    def test_save_to_file_overwrite(self):
        Rectangle.save_to_file([Rectangle(1, 1, 0, 0, 1),
                                Rectangle(2, 2, 0, 0, 2)])
        Rectangle.save_to_file([Rectangle(3, 3, 0, 0, 3)])
        with open("Rectangle.json") as f:
            self.assertEqual(len(Rectangle.from_json_string(f.read())), 1)

    def test_save_to_file_no_arg(self):
        with self.assertRaises(TypeError):
            Rectangle.save_to_file()

    def test_to_json_string(self):
        self.assertEqual(Rectangle.to_json_string(None), "[]")
        self.assertEqual(Rectangle.to_json_string([]), "[]")
        d = Rectangle(1, 1, 0, 0, 1).to_dictionary()
        self.assertEqual(Rectangle.from_json_string(
            Rectangle.to_json_string([d])), [d])

    def test_from_json_string(self):
        self.assertEqual(Rectangle.from_json_string(None), [])
        self.assertEqual(Rectangle.from_json_string(""), [])
        self.assertEqual(Rectangle.from_json_string('[{"id": 1}]'),
                         [{"id": 1}])

    def test_create(self):
        s1 = Rectangle(3, 4, 1, 2, 7)
        s2 = Rectangle.create(**s1.to_dictionary())
        self.assertEqual(str(s1), str(s2))
        self.assertIsNot(s1, s2)
        self.assertNotEqual(s1, s2)

    def test_create_partial(self):
        self.assertEqual(str(Rectangle.create(id=4, width=2, height=3)),
                         "[Rectangle] (4) 0/0 - 2/3")

    def test_load_from_file_missing(self):
        self.assertEqual(Rectangle.load_from_file(), [])

    def test_load_from_file(self):
        s1 = Rectangle(5, 6, 0, 0, 1)
        s2 = Rectangle(7, 8, 1, 1, 2)
        Rectangle.save_to_file([s1, s2])
        out = Rectangle.load_from_file()
        self.assertEqual([str(s) for s in out], [str(s1), str(s2)])
        self.assertIsInstance(out[0], Rectangle)
        self.assertIsNot(out[0], s1)

    def test_load_from_file_empty(self):
        Rectangle.save_to_file(None)
        self.assertEqual(Rectangle.load_from_file(), [])

    def test_is_base(self):
        self.assertIsInstance(Rectangle(1, 1), Base)

    def test_ids(self):
        self.assertEqual(Rectangle(10, 2).id, 1)
        self.assertEqual(Rectangle(2, 10).id, 2)
        self.assertEqual(Rectangle(10, 2, 0, 0, 12).id, 12)

    def test_defaults(self):
        r = Rectangle(3, 4)
        self.assertEqual((r.x, r.y), (0, 0))

    def test_attributes(self):
        r = Rectangle(1, 2, 3, 4, 5)
        self.assertEqual((r.width, r.height, r.x, r.y, r.id), (1, 2, 3, 4, 5))

    def test_private_attributes(self):
        r = Rectangle(1, 2, 3, 4)
        self.assertEqual(r._Rectangle__width, 1)
        self.assertEqual(r._Rectangle__height, 2)
        self.assertEqual(r._Rectangle__x, 3)
        self.assertEqual(r._Rectangle__y, 4)

    def test_missing_args(self):
        with self.assertRaises(TypeError):
            Rectangle()
        with self.assertRaises(TypeError):
            Rectangle(1)

    def test_setters(self):
        r = Rectangle(1, 1)
        r.width = 5
        r.height = 6
        r.x = 7
        r.y = 8
        self.assertEqual((r.width, r.height, r.x, r.y), (5, 6, 7, 8))

    def test_width_type(self):
        for bad in ("2", 2.5, None, [1], {}, (1,), True, float("nan")):
            with self.assertRaisesRegex(TypeError,
                                        "^width must be an integer$"):
                Rectangle(bad, 2)

    def test_height_type(self):
        for bad in ("2", 2.5, None, [1], {}, (1,), True):
            with self.assertRaisesRegex(TypeError,
                                        "^height must be an integer$"):
                Rectangle(2, bad)

    def test_x_type(self):
        for bad in ("2", 2.5, None, {}, True):
            with self.assertRaisesRegex(TypeError, "^x must be an integer$"):
                Rectangle(2, 2, bad)

    def test_y_type(self):
        for bad in ("2", 2.5, None, {}, True):
            with self.assertRaisesRegex(TypeError, "^y must be an integer$"):
                Rectangle(2, 2, 0, bad)

    def test_width_value(self):
        for bad in (0, -1, -100):
            with self.assertRaisesRegex(ValueError, "^width must be > 0$"):
                Rectangle(bad, 2)

    def test_height_value(self):
        for bad in (0, -1, -100):
            with self.assertRaisesRegex(ValueError, "^height must be > 0$"):
                Rectangle(2, bad)

    def test_x_value(self):
        with self.assertRaisesRegex(ValueError, "^x must be >= 0$"):
            Rectangle(2, 2, -1)

    def test_y_value(self):
        with self.assertRaisesRegex(ValueError, "^y must be >= 0$"):
            Rectangle(2, 2, 0, -1)

    def test_zero_offsets_allowed(self):
        r = Rectangle(1, 1, 0, 0)
        self.assertEqual((r.x, r.y), (0, 0))

    def test_setter_validation(self):
        r = Rectangle(10, 2)
        with self.assertRaisesRegex(ValueError, "width must be > 0"):
            r.width = -10
        with self.assertRaisesRegex(TypeError, "x must be an integer"):
            r.x = {}
        with self.assertRaisesRegex(ValueError, "height must be > 0"):
            r.height = 0
        with self.assertRaisesRegex(ValueError, "y must be >= 0"):
            r.y = -3

    def test_validation_order(self):
        with self.assertRaisesRegex(TypeError, "width must be an integer"):
            Rectangle("a", "b", "c", "d")
        with self.assertRaisesRegex(TypeError, "height must be an integer"):
            Rectangle(1, "b", "c", "d")
        with self.assertRaisesRegex(TypeError, "x must be an integer"):
            Rectangle(1, 1, "c", "d")

    def test_area(self):
        self.assertEqual(Rectangle(3, 2).area(), 6)
        self.assertEqual(Rectangle(2, 10).area(), 20)
        self.assertEqual(Rectangle(8, 7, 0, 0, 12).area(), 56)

    def test_area_after_change(self):
        r = Rectangle(3, 2)
        r.width = 10
        self.assertEqual(r.area(), 20)

    def test_area_big(self):
        self.assertEqual(Rectangle(10 ** 10, 10 ** 10).area(), 10 ** 20)

    def test_area_arg(self):
        with self.assertRaises(TypeError):
            Rectangle(1, 1).area(1)

    def test_display(self):
        self.assertEqual(shown(Rectangle(4, 6)), "####\n" * 6)
        self.assertEqual(shown(Rectangle(2, 2)), "##\n##\n")

    def test_display_xy(self):
        self.assertEqual(shown(Rectangle(2, 3, 2, 2)),
                         "\n\n  ##\n  ##\n  ##\n")
        self.assertEqual(shown(Rectangle(3, 2, 1, 0)), " ###\n ###\n")

    def test_display_one(self):
        self.assertEqual(shown(Rectangle(1, 1)), "#\n")

    def test_display_arg(self):
        with self.assertRaises(TypeError):
            Rectangle(1, 1).display(1)

    def test_str(self):
        self.assertEqual(str(Rectangle(4, 6, 2, 1, 12)),
                         "[Rectangle] (12) 2/1 - 4/6")
        self.assertEqual(str(Rectangle(5, 5, 1)),
                         "[Rectangle] (1) 1/0 - 5/5")

    def test_str_after_change(self):
        r = Rectangle(1, 1, 0, 0, 3)
        r.width = 9
        self.assertEqual(str(r), "[Rectangle] (3) 0/0 - 9/1")

    def test_update_args(self):
        r = Rectangle(10, 10, 10, 10)
        self.assertEqual(str(r), "[Rectangle] (1) 10/10 - 10/10")
        r.update(89)
        self.assertEqual(str(r), "[Rectangle] (89) 10/10 - 10/10")
        r.update(89, 2)
        self.assertEqual(str(r), "[Rectangle] (89) 10/10 - 2/10")
        r.update(89, 2, 3)
        self.assertEqual(str(r), "[Rectangle] (89) 10/10 - 2/3")
        r.update(89, 2, 3, 4)
        self.assertEqual(str(r), "[Rectangle] (89) 4/10 - 2/3")
        r.update(89, 2, 3, 4, 5)
        self.assertEqual(str(r), "[Rectangle] (89) 4/5 - 2/3")

    def test_update_too_many_args(self):
        r = Rectangle(1, 1, 0, 0, 1)
        r.update(2, 3, 4, 5, 6, 7, 8)
        self.assertEqual(str(r), "[Rectangle] (2) 5/6 - 3/4")

    def test_update_no_args(self):
        r = Rectangle(1, 1, 0, 0, 1)
        r.update()
        self.assertEqual(str(r), "[Rectangle] (1) 0/0 - 1/1")

    def test_update_kwargs(self):
        r = Rectangle(10, 10, 10, 10)
        r.update(height=1)
        self.assertEqual(str(r), "[Rectangle] (1) 10/10 - 10/1")
        r.update(width=1, x=2)
        self.assertEqual(str(r), "[Rectangle] (1) 2/10 - 1/1")
        r.update(y=1, width=2, x=3, id=89)
        self.assertEqual(str(r), "[Rectangle] (89) 3/1 - 2/1")
        r.update(x=1, height=2, y=3, width=4)
        self.assertEqual(str(r), "[Rectangle] (89) 1/3 - 4/2")

    def test_update_args_beat_kwargs(self):
        r = Rectangle(1, 1, 0, 0, 1)
        r.update(5, width=9)
        self.assertEqual(r.id, 5)
        self.assertEqual(r.width, 1)

    def test_update_unknown_kwarg(self):
        r = Rectangle(1, 1, 0, 0, 1)
        r.update(foo=3)
        self.assertFalse(hasattr(r, "foo"))

    def test_update_validation(self):
        r = Rectangle(1, 1)
        with self.assertRaises(TypeError):
            r.update(1, "2")
        with self.assertRaises(ValueError):
            r.update(1, 2, 3, -4)
        with self.assertRaises(ValueError):
            r.update(width=0)

    def test_to_dictionary(self):
        d = Rectangle(10, 2, 1, 9, 1).to_dictionary()
        self.assertEqual(d, {"x": 1, "y": 9, "id": 1, "height": 2,
                             "width": 10})
        self.assertIsInstance(d, dict)

    def test_to_dictionary_is_a_copy(self):
        r = Rectangle(1, 1, 0, 0, 1)
        r.to_dictionary()["width"] = 50
        self.assertEqual(r.width, 1)

    def test_dictionary_round_trip(self):
        r1 = Rectangle(10, 2, 1, 9, 1)
        r2 = Rectangle(1, 1)
        r2.update(**r1.to_dictionary())
        self.assertEqual(str(r1), str(r2))
        self.assertIsNot(r1, r2)

    def test_to_dictionary_arg(self):
        with self.assertRaises(TypeError):
            Rectangle(1, 1).to_dictionary(1)


if __name__ == "__main__":
    unittest.main()
