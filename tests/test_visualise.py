import os

from py_pdf_parser.loaders import load_file
from py_pdf_parser.visualise.main import PDFVisualiser

from .base import BaseVisualiseTestCase


class TestVisualise(BaseVisualiseTestCase):
    def test_visualise(self):
        file_path = os.path.join(
            os.path.dirname(__file__), "../docs/source/example_files/tables.pdf"
        )

        FONT_MAPPING = {
            "BAAAAA+LiberationSerif-Bold,12.0": "header",
            "CAAAAA+LiberationSerif,12.0": "table_element",
        }
        document = load_file(file_path, font_mapping=FONT_MAPPING)

        visualiser = PDFVisualiser(
            self.root, document, show_info=True, width=1920, height=1080
        )

        self.check_images(visualiser, "tables1")

        visualiser.toolbar._buttons["Next page"].invoke()
        self.check_images(visualiser, "tables2")

    def test_visualise_sections(self):
        file_path = os.path.join(
            os.path.dirname(__file__), "../docs/source/example_files/tables.pdf"
        )
        document = load_file(file_path)
        elements = document.elements.filter_by_page(1)

        # This is just the first title, so we can draw a simple rectangle around it
        document.sectioning.create_section("simple", elements[0], elements[0])
        # This is the last element of one row and the first element of the next, which
        # are not next to each other and so need separate outlines
        document.sectioning.create_section("split", elements[4], elements[5])

        visualiser = PDFVisualiser(self.root, document, width=1920, height=1080)
        ax = visualiser._PDFVisualiser__ax

        colours = [line.get_color() for line in ax.lines]
        self.assertEqual(len(colours), 3)
        self.assertNotEqual(colours[0], colours[1])
        self.assertEqual(colours[1], colours[2])

        # Each section should only be in the legend once
        legend_labels = [text.get_text() for text in ax.get_legend().get_texts()]
        self.assertEqual(legend_labels, ["simple_0", "split_0"])

        # Each element should have an outline around it
        for element in [elements[0], elements[4], elements[5]]:
            bbox = element.bounding_box
            self.assertTrue(
                any(
                    min(line.get_xdata()) <= bbox.x0
                    and max(line.get_xdata()) >= bbox.x1
                    and min(line.get_ydata()) <= bbox.y0
                    and max(line.get_ydata()) >= bbox.y1
                    for line in ax.lines
                )
            )
