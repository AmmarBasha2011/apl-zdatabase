"""مولّد تلقائياً — مكتبة zdatabase لـ APL.

مكتبة zDataBase للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية zDataBase، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ZDATABASE_FUNCS = {
    "ز_بيانات_أساس_اسينكو_بيانات_أساس_AZ_قائمة": "zDataBase.asynco.DataBase.AZList",
    "ز_بيانات_أساس_اسينكو_بيانات_أساس_AZ_قائمة_ساف": "zDataBase.asynco.DataBase.AZList.save",
    "ز_بيانات_أساس_اسينكو_بيانات_أساس_AZ_قاموس": "zDataBase.asynco.DataBase.AZDict",
    "ز_بيانات_أساس_اسينكو_بيانات_أساس_AZ_قاموس_ساف": "zDataBase.asynco.DataBase.AZDict.save",
    "ز_بيانات_أساس_اسينكو_بيانات_أساس_AZ_قيمة": "zDataBase.asynco.DataBase.AZValue",
    "ز_بيانات_أساس_اسينكو_بيانات_أساس_AZ_قيمة_جلب": "zDataBase.asynco.DataBase.AZValue.get",
    "ز_بيانات_أساس_اسينكو_بيانات_أساس_AZ_قيمة_ساف": "zDataBase.asynco.DataBase.AZValue.save",
    "ز_بيانات_أساس_اسينكو_بيانات_أساس_AZ_قيمة_ضبط": "zDataBase.asynco.DataBase.AZValue.set",
    "ز_بيانات_أساس_اسينكو_بيانات_أساس_A_موديل": "zDataBase.asynco.DataBase.AModel",
    "ز_بيانات_أساس_اسينكو_بيانات_أساس_A_موديل_إلى_قاموس": "zDataBase.asynco.DataBase.AModel.to_dict",
    "ز_بيانات_أساس_اسينكو_بيانات_أساس_A_موديل_تابل_اسم": "zDataBase.asynco.DataBase.AModel.table_name",
    "ز_بيانات_أساس_اسينكو_بيانات_أساس_A_موديل_فروم_قاموس": "zDataBase.asynco.DataBase.AModel.from_dict",
    "ز_بيانات_أساس_اسينكو_بيانات_أساس_اسينك_بيانات_أساس": "zDataBase.asynco.DataBase.AsyncDataBase",
    "ز_بيانات_أساس_اسينكو_بيانات_أساس_اسينك_بيانات_أساس_أغلق": "zDataBase.asynco.DataBase.AsyncDataBase.close",
    "ز_بيانات_أساس_اسينكو_بيانات_أساس_اسينك_بيانات_أساس_احذف": "zDataBase.asynco.DataBase.AsyncDataBase.delete",
    "ز_بيانات_أساس_اسينكو_بيانات_أساس_اسينك_بيانات_أساس_افتح": "zDataBase.asynco.DataBase.AsyncDataBase.open",
    "ز_بيانات_أساس_اسينكو_بيانات_أساس_اسينك_بيانات_أساس_امسح": "zDataBase.asynco.DataBase.AsyncDataBase.clear",
    "ز_بيانات_أساس_اسينكو_بيانات_أساس_اسينك_بيانات_أساس_جلب": "zDataBase.asynco.DataBase.AsyncDataBase.get",
    "ز_بيانات_أساس_اسينكو_بيانات_أساس_اسينك_بيانات_أساس_ساف": "zDataBase.asynco.DataBase.AsyncDataBase.save",
    "ز_بيانات_أساس_اسينكو_بيانات_أساس_اسينك_بيانات_أساس_ضبط": "zDataBase.asynco.DataBase.AsyncDataBase.set",
}

ZDATABASE_CONSTS = {
}

IMPORT_MODULES = ['zDataBase', 'zDataBase.DataBase', 'zDataBase.asynco.DataBase']
IMPORT_CHECK = r"(?<![\w.])(?:zDataBase)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ZDATABASE_HELP = [
    "# zdatabase - مكتبة zDataBase للغة APL",
]

_ZDATABASE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _zdatabase_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ZDATABASE_CONSTS:
        return ZDATABASE_CONSTS[word]
    if word in ZDATABASE_FUNCS:
        return ZDATABASE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ZDATABASE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ZDATABASE_TOKEN.sub(_zdatabase_replace, text)
