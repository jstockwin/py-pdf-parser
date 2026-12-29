Compatibility
=============

This page describes what you can rely on from version 1.0 onwards. Until 1.0 is released, any minor version (e.g. 0.14.0) may contain breaking changes, which will be listed in the :doc:`CHANGELOG`.

Public API
----------

The following are public. Please import them from the modules shown.

.. list-table::
   :header-rows: 1
   :widths: 35 65

   * - Module
     - Public names
   * - ``py_pdf_parser.loaders``
     - :func:`~py_pdf_parser.loaders.load_file`, :func:`~py_pdf_parser.loaders.load`, :class:`~py_pdf_parser.loaders.Page`
   * - ``py_pdf_parser.components``
     - :class:`~py_pdf_parser.components.PDFDocument`, :class:`~py_pdf_parser.components.PDFPage`, :class:`~py_pdf_parser.components.PDFElement`, :class:`~py_pdf_parser.components.ElementOrdering`
   * - ``py_pdf_parser.filtering``
     - :class:`~py_pdf_parser.filtering.ElementList`
   * - ``py_pdf_parser.sectioning``
     - :class:`~py_pdf_parser.sectioning.Sectioning`, :class:`~py_pdf_parser.sectioning.Section`
   * - ``py_pdf_parser.tables``
     - :func:`~py_pdf_parser.tables.extract_simple_table`, :func:`~py_pdf_parser.tables.extract_table`, :func:`~py_pdf_parser.tables.add_header_to_table`, :func:`~py_pdf_parser.tables.get_text_from_table`
   * - ``py_pdf_parser.common``
     - :class:`~py_pdf_parser.common.BoundingBox`
   * - ``py_pdf_parser.visualise``
     - :func:`~py_pdf_parser.visualise.main.visualise`
   * - ``py_pdf_parser.exceptions``
     - All of the exceptions listed in the :doc:`reference/exceptions` reference

For these names, the public API is the behaviour, arguments, attributes and methods described in the :doc:`reference/index`.

You should not create a ``PDFPage``, ``PDFElement``, ``Section`` or ``Sectioning`` yourself, but get them from a ``PDFDocument``. The arguments used to create them are not public.

Anything else is private and may change in any release. This includes any name starting with an underscore, anything not listed above even if it can be imported, and the exact wording of error messages.

Versioning
----------

We follow `Semantic Versioning <https://semver.org/spec/v2.0.0.html>`_:

- Major versions (e.g. 2.0.0) may contain breaking changes to the public API.
- Minor versions (e.g. 1.1.0) add functionality, and may deprecate parts of the public API.
- Patch versions (e.g. 1.0.1) contain bug fixes.

Fixing a bug can change the output for some PDFs. We don't consider this a breaking change if the old behaviour contradicted the documentation, but it will be listed in the :doc:`CHANGELOG`.

Deprecations
------------

Before we remove or change part of the public API in a breaking way:

- Using it will raise a ``DeprecationWarning``, which says what to use instead where there is a replacement.
- The deprecation will be listed in the :doc:`CHANGELOG`.
- It will keep working for the rest of that major version, and the warning will be in at least one minor release before the major version which removes it.

Python hides most ``DeprecationWarning``\s by default. To see them, run your code with ``python -W default``, or run your tests with pytest, which shows them.

Changes from PDF Miner
----------------------

We use `pdfminer.six <https://github.com/pdfminer/pdfminer.six>`_ to read PDFs, so it decides how text is grouped into elements, as well as their text, fonts and positions. A new version of it can change these, even if nothing has changed in Py PDF Parser.

We don't consider this a breaking change. We will only raise the minimum version of pdfminer.six in a minor or major version, unless it is needed to fix a serious problem, and will list it in the :doc:`CHANGELOG`.

If you rely on the exact output, we recommend that you pin the version of ``pdfminer.six`` as well as ``py-pdf-parser``, and test your code against example PDFs before upgrading either of them.

The objects from pdfminer.six which we give you access to, such as ``PDFElement.original_element``, are covered by its own compatibility policy and not by ours.

Python Versions And Platforms
-----------------------------

Version 1.0 will support Python 3.11 and newer. After that, we may drop a Python version in a minor release once it has `reached its end of life <https://devguide.python.org/versions/>`_. We won't drop one in a patch release.

We run our tests on Linux. We expect Py PDF Parser to work on macOS and Windows, but don't test it there.
