"""مولّد تلقائياً — مكتبة pytest_test_groups لـ APL.

مكتبة pytest_test_groups للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_test_groups، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_TEST_GROUPS_FUNCS = {
    "بيتيست_تيست_جراوبس_بيتيست_ادوبتيون": "pytest_test_groups.pytest_addoption",
    "بيتيست_تيست_جراوبس_بيتيست_كوليكتيون_موديفيتيمس": "pytest_test_groups.pytest_collection_modifyitems",
    "بيتيست_تيست_جراوبس_جلب_جمّع_افتراضي": "pytest_test_groups.get_group_default",
    "بيتيست_تيست_جراوبس_جلب_جمّع_حسب_فيلينام": "pytest_test_groups.get_group_by_filename",
    "بيتيست_تيست_جراوبس_جمّع_حسب": "pytest_test_groups.GroupBy",
    "بيتيست_تيست_جراوبس_نص_ينوم": "pytest_test_groups.StrEnum",
}

PYTEST_TEST_GROUPS_CONSTS = {
    "بيتيست_تيست_جراوبس_جمّع_حسب_افتراضي": "pytest_test_groups.GroupBy.DEFAULT",
    "بيتيست_تيست_جراوبس_جمّع_حسب_فيلينام": "pytest_test_groups.GroupBy.FILENAME",
}

IMPORT_MODULES = ['pytest_test_groups']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_test_groups)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_TEST_GROUPS_HELP = [
    "# pytest_test_groups - مكتبة pytest_test_groups للغة APL",
]

_PYTEST_TEST_GROUPS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_test_groups_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_TEST_GROUPS_CONSTS:
        return PYTEST_TEST_GROUPS_CONSTS[word]
    if word in PYTEST_TEST_GROUPS_FUNCS:
        return PYTEST_TEST_GROUPS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_TEST_GROUPS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_TEST_GROUPS_TOKEN.sub(_pytest_test_groups_replace, text)
