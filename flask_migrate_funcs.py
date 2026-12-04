"""مولّد تلقائياً — مكتبة flask_migrate لـ APL.

مكتبة flask_migrate للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية flask_migrate، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLASK_MIGRATE_FUNCS = {
    "فلاسك_ميجرات_إعداد": "flask_migrate.Config",
    "فلاسك_ميجرات_إعداد_جلب_تيمبلات_ديريكتوري": "flask_migrate.Config.get_template_directory",
    "فلاسك_ميجرات_برانتشيس": "flask_migrate.branches",
    "فلاسك_ميجرات_تشيك": "flask_migrate.check",
    "فلاسك_ميجرات_دونجراد": "flask_migrate.downgrade",
    "فلاسك_ميجرات_ريفيسيون": "flask_migrate.revision",
    "فلاسك_ميجرات_ستامب": "flask_migrate.stamp",
    "فلاسك_ميجرات_شو": "flask_migrate.show",
    "فلاسك_ميجرات_قائمة_تيمبلاتيس": "flask_migrate.list_templates",
    "فلاسك_ميجرات_كاتش_يرورس": "flask_migrate.catch_errors",
    "فلاسك_ميجرات_كورينت": "flask_migrate.current",
    "فلاسك_ميجرات_ميجرات": "flask_migrate.Migrate",
    "فلاسك_ميجرات_ميجرات_2": "flask_migrate.migrate",
    "فلاسك_ميجرات_ميجرات_استدعاء_كونفيجور_كالباكس": "flask_migrate.Migrate.call_configure_callbacks",
    "فلاسك_ميجرات_ميجرات_جلب_إعداد": "flask_migrate.Migrate.get_config",
    "فلاسك_ميجرات_ميجرات_كونفيجور": "flask_migrate.Migrate.configure",
    "فلاسك_ميجرات_ميجرات_ينيت_اب": "flask_migrate.Migrate.init_app",
    "فلاسك_ميجرات_ميرج": "flask_migrate.merge",
    "فلاسك_ميجرات_هيدس": "flask_migrate.heads",
    "فلاسك_ميجرات_هيستوري": "flask_migrate.history",
    "فلاسك_ميجرات_وبجراد": "flask_migrate.upgrade",
    "فلاسك_ميجرات_يديت": "flask_migrate.edit",
    "فلاسك_ميجرات_ينيت": "flask_migrate.init",
}

FLASK_MIGRATE_CONSTS = {
}

IMPORT_MODULES = ['flask_migrate']
IMPORT_CHECK = r"(?<![\w.])(?:flask_migrate)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLASK_MIGRATE_HELP = [
    "# flask_migrate - مكتبة flask_migrate للغة APL",
]

_FLASK_MIGRATE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _flask_migrate_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLASK_MIGRATE_CONSTS:
        return FLASK_MIGRATE_CONSTS[word]
    if word in FLASK_MIGRATE_FUNCS:
        return FLASK_MIGRATE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLASK_MIGRATE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLASK_MIGRATE_TOKEN.sub(_flask_migrate_replace, text)
