import os
import unittest
from unittest.mock import patch
from tempfile import TemporaryDirectory

import openpyxl
from unittest.mock import Mock
from spread import Ui_Spreadsheet, Activity
from schedule import parse_rows, worksheet_rows


class ScheduleTests(unittest.TestCase):
    def test_errors(self):
        first = ["1", "Survey", "1", ""]
        for row in [["1","A","2",""], ["2","B","0",""], ["2","C","2","2"],
                    ["2","D","2","1,1"], ["2","E","2","3"], ["","","",""]]:
            with self.subTest(row=row), self.assertRaises(ValueError):
                parse_rows([first, row, ["3","F","1","1"]])

    def test_round_trip(self):
        with TemporaryDirectory() as folder, patch("os.path.expanduser", return_value=folder):
            ui = Ui_Spreadsheet()
            ui.label = Mock()
            ui.label.text.return_value = "Trial"
            ui.collect_data = lambda: [Activity(10, "Survey", 1, []), Activity(20, "Dig", 2, [0])]
            self.assertEqual(ui.save_to_excel(), 1)
            wb = openpyxl.load_workbook(os.path.join(folder, "Trial.xlsx"))
            rows = worksheet_rows(wb.active.values)
            wb.close()
            tasks = parse_rows([["" if x is None else str(x) for x in row] for row in rows])
            self.assertEqual(tasks, [(10, "Survey", 1, []), (20, "Dig", 2, [0])])
