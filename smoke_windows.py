"""Run with Python 3.12 on Windows. Set QT_QPA_PLATFORM=offscreen for CI."""
import os
from tempfile import TemporaryDirectory
from unittest.mock import patch

from PyQt5 import QtWidgets
import openpyxl

from dash import Ui_Dashboard


def main():
    app = QtWidgets.QApplication(["AOA"])
    window = QtWidgets.QMainWindow()
    dashboard = Ui_Dashboard()
    dashboard.setupUi(window)
    window.show()
    app.processEvents()
    assert window.isVisible()
    dashboard.create("Trial")
    app.processEvents()
    sheet = dashboard.ui
    assert dashboard.window.isVisible() and sheet.Save.isVisible()
    sheet.populate_table([(10, "Survey", 1, None), (20, "Dig", 2, 1)])
    with TemporaryDirectory() as folder, patch("os.path.expanduser", return_value=folder):
        sheet.Save.click()
        book = openpyxl.load_workbook(os.path.join(folder, "Trial.xlsx"))
        sheet.populate_table(list(book.active.values))
        book.close()
        tasks = sheet.collect_data()
        assert len(tasks) == 2 and tasks[1].predecessors_indices == [0]
    dashboard.window.close()
    print("Dashboard, spreadsheet, Save Excel and reload passed")


if __name__ == "__main__":
    main()
