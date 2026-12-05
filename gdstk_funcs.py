"""مولّد تلقائياً — مكتبة gdstk لـ APL.

مكتبة gdstk للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية gdstk، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GDSTK_FUNCS = {
    "جدستك_بوليجون": "gdstk.Polygon",
    "جدستك_بوليجون_ابلي_ريبيتيتيون": "gdstk.Polygon.apply_repetition",
    "جدستك_بوليجون_احذف_بروبيرتي": "gdstk.Polygon.delete_property",
    "جدستك_بوليجون_احذف_جدس_بروبيرتي": "gdstk.Polygon.delete_gds_property",
    "جدستك_بوليجون_اري": "gdstk.Polygon.area",
    "جدستك_بوليجون_انسخ": "gdstk.Polygon.copy",
    "جدستك_بوليجون_باوندينج_بوكس": "gdstk.Polygon.bounding_box",
    "جدستك_بوليجون_بيريميتير": "gdstk.Polygon.perimeter",
    "جدستك_بوليجون_ترانسفورم": "gdstk.Polygon.transform",
    "جدستك_بوليجون_ترانسلات": "gdstk.Polygon.translate",
    "جدستك_بوليجون_جلب_بروبيرتي": "gdstk.Polygon.get_property",
    "جدستك_بوليجون_جلب_جدس_بروبيرتي": "gdstk.Polygon.get_gds_property",
    "جدستك_بوليجون_دوّر": "gdstk.Polygon.rotate",
    "جدستك_بوليجون_سكال": "gdstk.Polygon.scale",
    "جدستك_بوليجون_ضبط_بروبيرتي": "gdstk.Polygon.set_property",
    "جدستك_بوليجون_ضبط_جدس_بروبيرتي": "gdstk.Polygon.set_gds_property",
    "جدستك_بوليجون_فراكتور": "gdstk.Polygon.fracture",
    "جدستك_بوليجون_فيليت": "gdstk.Polygon.fillet",
    "جدستك_بوليجون_ميرور": "gdstk.Polygon.mirror",
    "جدستك_بوليجون_يحتوي": "gdstk.Polygon.contain",
    "جدستك_بوليجون_يحتوي_أي": "gdstk.Polygon.contain_any",
    "جدستك_بوليجون_يحتوي_كل": "gdstk.Polygon.contain_all",
    "جدستك_جدس_وريتير": "gdstk.GdsWriter",
    "جدستك_جدس_وريتير_أغلق": "gdstk.GdsWriter.close",
    "جدستك_جدس_وريتير_اكتب": "gdstk.GdsWriter.write",
    "جدستك_راو_سيل": "gdstk.RawCell",
    "جدستك_راو_سيل_ديبيندينسيس": "gdstk.RawCell.dependencies",
    "جدستك_روبوست_مسار": "gdstk.RobustPath",
    "جدستك_روبوست_مسار_إلى_بوليجونس": "gdstk.RobustPath.to_polygons",
    "جدستك_روبوست_مسار_ابلي_ريبيتيتيون": "gdstk.RobustPath.apply_repetition",
    "جدستك_روبوست_مسار_احذف_بروبيرتي": "gdstk.RobustPath.delete_property",
    "جدستك_روبوست_مسار_احذف_جدس_بروبيرتي": "gdstk.RobustPath.delete_gds_property",
    "جدستك_روبوست_مسار_ارك": "gdstk.RobustPath.arc",
    "جدستك_روبوست_مسار_انسخ": "gdstk.RobustPath.copy",
    "جدستك_روبوست_مسار_باراميتريك": "gdstk.RobustPath.parametric",
    "جدستك_روبوست_مسار_بوسيتيون": "gdstk.RobustPath.position",
    "جدستك_روبوست_مسار_بيزير": "gdstk.RobustPath.bezier",
    "جدستك_روبوست_مسار_ترانسلات": "gdstk.RobustPath.translate",
    "جدستك_روبوست_مسار_تورن": "gdstk.RobustPath.turn",
    "جدستك_روبوست_مسار_جرادينت": "gdstk.RobustPath.gradient",
    "جدستك_روبوست_مسار_جلب_بروبيرتي": "gdstk.RobustPath.get_property",
    "جدستك_روبوست_مسار_جلب_جدس_بروبيرتي": "gdstk.RobustPath.get_gds_property",
    "جدستك_روبوست_مسار_دوّر": "gdstk.RobustPath.rotate",
    "جدستك_روبوست_مسار_سبين": "gdstk.RobustPath.spine",
    "جدستك_روبوست_مسار_سكال": "gdstk.RobustPath.scale",
    "جدستك_روبوست_مسار_سيجمينت": "gdstk.RobustPath.segment",
    "جدستك_روبوست_مسار_ضبط_بروبيرتي": "gdstk.RobustPath.set_property",
    "جدستك_روبوست_مسار_ضبط_جدس_بروبيرتي": "gdstk.RobustPath.set_gds_property",
    "جدستك_روبوست_مسار_ضبط_داتاتيبيس": "gdstk.RobustPath.set_datatypes",
    "جدستك_روبوست_مسار_ضبط_ليرس": "gdstk.RobustPath.set_layers",
    "جدستك_روبوست_مسار_ضبط_نهاية": "gdstk.RobustPath.set_ends",
    "جدستك_روبوست_مسار_فيرتيكال": "gdstk.RobustPath.vertical",
    "جدستك_روبوست_مسار_كوادراتيك": "gdstk.RobustPath.quadratic",
    "جدستك_روبوست_مسار_كوادراتيك_سموث": "gdstk.RobustPath.quadratic_smooth",
    "جدستك_روبوست_مسار_كوبيك": "gdstk.RobustPath.cubic",
    "جدستك_روبوست_مسار_كوبيك_سموث": "gdstk.RobustPath.cubic_smooth",
    "جدستك_روبوست_مسار_كوماندس": "gdstk.RobustPath.commands",
    "جدستك_روبوست_مسار_مسار_سبينيس": "gdstk.RobustPath.path_spines",
    "جدستك_روبوست_مسار_ميرور": "gdstk.RobustPath.mirror",
    "جدستك_روبوست_مسار_هوريزونتال": "gdstk.RobustPath.horizontal",
    "جدستك_روبوست_مسار_وفسيتس": "gdstk.RobustPath.offsets",
    "جدستك_روبوست_مسار_ويدثس": "gdstk.RobustPath.widths",
    "جدستك_روبوست_مسار_ينتيربولاتيون": "gdstk.RobustPath.interpolation",
    "جدستك_ريبيتيتيون": "gdstk.Repetition",
    "جدستك_ريبيتيتيون_جلب_وفسيتس": "gdstk.Repetition.get_offsets",
    "جدستك_ريث_بيانات": "gdstk.RaithData",
    "جدستك_ريفيرينك": "gdstk.Reference",
    "جدستك_ريفيرينك_ابلي_ريبيتيتيون": "gdstk.Reference.apply_repetition",
    "جدستك_ريفيرينك_احذف_بروبيرتي": "gdstk.Reference.delete_property",
    "جدستك_ريفيرينك_احذف_جدس_بروبيرتي": "gdstk.Reference.delete_gds_property",
    "جدستك_ريفيرينك_انسخ": "gdstk.Reference.copy",
    "جدستك_ريفيرينك_باوندينج_بوكس": "gdstk.Reference.bounding_box",
    "جدستك_ريفيرينك_جلب_باثس": "gdstk.Reference.get_paths",
    "جدستك_ريفيرينك_جلب_بروبيرتي": "gdstk.Reference.get_property",
    "جدستك_ريفيرينك_جلب_بوليجونس": "gdstk.Reference.get_polygons",
    "جدستك_ريفيرينك_جلب_جدس_بروبيرتي": "gdstk.Reference.get_gds_property",
    "جدستك_ريفيرينك_جلب_لابيلس": "gdstk.Reference.get_labels",
    "جدستك_ريفيرينك_ضبط_بروبيرتي": "gdstk.Reference.set_property",
    "جدستك_ريفيرينك_ضبط_جدس_بروبيرتي": "gdstk.Reference.set_gds_property",
    "جدستك_ريفيرينك_كونفيكس_هول": "gdstk.Reference.convex_hull",
    "جدستك_سيل": "gdstk.Cell",
    "جدستك_سيل_أضف": "gdstk.Cell.add",
    "جدستك_سيل_احذف": "gdstk.Cell.remove",
    "جدستك_سيل_احذف_بروبيرتي": "gdstk.Cell.delete_property",
    "جدستك_سيل_اري": "gdstk.Cell.area",
    "جدستك_سيل_اكتب_سفج": "gdstk.Cell.write_svg",
    "جدستك_سيل_انسخ": "gdstk.Cell.copy",
    "جدستك_سيل_باوندينج_بوكس": "gdstk.Cell.bounding_box",
    "جدستك_سيل_جلب_باثس": "gdstk.Cell.get_paths",
    "جدستك_سيل_جلب_بروبيرتي": "gdstk.Cell.get_property",
    "جدستك_سيل_جلب_بوليجونس": "gdstk.Cell.get_polygons",
    "جدستك_سيل_جلب_لابيلس": "gdstk.Cell.get_labels",
    "جدستك_سيل_ديبيندينسيس": "gdstk.Cell.dependencies",
    "جدستك_سيل_ريماب": "gdstk.Cell.remap",
    "جدستك_سيل_سطّح": "gdstk.Cell.flatten",
    "جدستك_سيل_صفّي": "gdstk.Cell.filter",
    "جدستك_سيل_ضبط_بروبيرتي": "gdstk.Cell.set_property",
    "جدستك_سيل_كونفيكس_هول": "gdstk.Cell.convex_hull",
    "جدستك_فليكس_مسار": "gdstk.FlexPath",
    "جدستك_فليكس_مسار_إلى_بوليجونس": "gdstk.FlexPath.to_polygons",
    "جدستك_فليكس_مسار_ابلي_ريبيتيتيون": "gdstk.FlexPath.apply_repetition",
    "جدستك_فليكس_مسار_احذف_بروبيرتي": "gdstk.FlexPath.delete_property",
    "جدستك_فليكس_مسار_احذف_جدس_بروبيرتي": "gdstk.FlexPath.delete_gds_property",
    "جدستك_فليكس_مسار_ارك": "gdstk.FlexPath.arc",
    "جدستك_فليكس_مسار_انسخ": "gdstk.FlexPath.copy",
    "جدستك_فليكس_مسار_باراميتريك": "gdstk.FlexPath.parametric",
    "جدستك_فليكس_مسار_بيزير": "gdstk.FlexPath.bezier",
    "جدستك_فليكس_مسار_ترانسلات": "gdstk.FlexPath.translate",
    "جدستك_فليكس_مسار_تورن": "gdstk.FlexPath.turn",
    "جدستك_فليكس_مسار_جلب_بروبيرتي": "gdstk.FlexPath.get_property",
    "جدستك_فليكس_مسار_جلب_جدس_بروبيرتي": "gdstk.FlexPath.get_gds_property",
    "جدستك_فليكس_مسار_دوّر": "gdstk.FlexPath.rotate",
    "جدستك_فليكس_مسار_سبين": "gdstk.FlexPath.spine",
    "جدستك_فليكس_مسار_سكال": "gdstk.FlexPath.scale",
    "جدستك_فليكس_مسار_سيجمينت": "gdstk.FlexPath.segment",
    "جدستك_فليكس_مسار_ضبط_بروبيرتي": "gdstk.FlexPath.set_property",
    "جدستك_فليكس_مسار_ضبط_بيند_راديوس": "gdstk.FlexPath.set_bend_radius",
    "جدستك_فليكس_مسار_ضبط_بيند_فونكتيون": "gdstk.FlexPath.set_bend_function",
    "جدستك_فليكس_مسار_ضبط_جدس_بروبيرتي": "gdstk.FlexPath.set_gds_property",
    "جدستك_فليكس_مسار_ضبط_جوينس": "gdstk.FlexPath.set_joins",
    "جدستك_فليكس_مسار_ضبط_داتاتيبيس": "gdstk.FlexPath.set_datatypes",
    "جدستك_فليكس_مسار_ضبط_ليرس": "gdstk.FlexPath.set_layers",
    "جدستك_فليكس_مسار_ضبط_نهاية": "gdstk.FlexPath.set_ends",
    "جدستك_فليكس_مسار_فيرتيكال": "gdstk.FlexPath.vertical",
    "جدستك_فليكس_مسار_كوادراتيك": "gdstk.FlexPath.quadratic",
    "جدستك_فليكس_مسار_كوادراتيك_سموث": "gdstk.FlexPath.quadratic_smooth",
    "جدستك_فليكس_مسار_كوبيك": "gdstk.FlexPath.cubic",
    "جدستك_فليكس_مسار_كوبيك_سموث": "gdstk.FlexPath.cubic_smooth",
    "جدستك_فليكس_مسار_كوماندس": "gdstk.FlexPath.commands",
    "جدستك_فليكس_مسار_مسار_سبينيس": "gdstk.FlexPath.path_spines",
    "جدستك_فليكس_مسار_ميرور": "gdstk.FlexPath.mirror",
    "جدستك_فليكس_مسار_هوريزونتال": "gdstk.FlexPath.horizontal",
    "جدستك_فليكس_مسار_وفسيتس": "gdstk.FlexPath.offsets",
    "جدستك_فليكس_مسار_ويدثس": "gdstk.FlexPath.widths",
    "جدستك_فليكس_مسار_ينتيربولاتيون": "gdstk.FlexPath.interpolation",
    "جدستك_كورف": "gdstk.Curve",
    "جدستك_كورف_ارك": "gdstk.Curve.arc",
    "جدستك_كورف_باراميتريك": "gdstk.Curve.parametric",
    "جدستك_كورف_بوينتس": "gdstk.Curve.points",
    "جدستك_كورف_بيزير": "gdstk.Curve.bezier",
    "جدستك_كورف_تورن": "gdstk.Curve.turn",
    "جدستك_كورف_سيجمينت": "gdstk.Curve.segment",
    "جدستك_كورف_فيرتيكال": "gdstk.Curve.vertical",
    "جدستك_كورف_كوادراتيك": "gdstk.Curve.quadratic",
    "جدستك_كورف_كوادراتيك_سموث": "gdstk.Curve.quadratic_smooth",
    "جدستك_كورف_كوبيك": "gdstk.Curve.cubic",
    "جدستك_كورف_كوبيك_سموث": "gdstk.Curve.cubic_smooth",
    "جدستك_كورف_كوماندس": "gdstk.Curve.commands",
    "جدستك_كورف_هوريزونتال": "gdstk.Curve.horizontal",
    "جدستك_كورف_ينتيربولاتيون": "gdstk.Curve.interpolation",
    "جدستك_لابيل": "gdstk.Label",
    "جدستك_لابيل_ابلي_ريبيتيتيون": "gdstk.Label.apply_repetition",
    "جدستك_لابيل_احذف_بروبيرتي": "gdstk.Label.delete_property",
    "جدستك_لابيل_احذف_جدس_بروبيرتي": "gdstk.Label.delete_gds_property",
    "جدستك_لابيل_انسخ": "gdstk.Label.copy",
    "جدستك_لابيل_جلب_بروبيرتي": "gdstk.Label.get_property",
    "جدستك_لابيل_جلب_جدس_بروبيرتي": "gdstk.Label.get_gds_property",
    "جدستك_لابيل_ضبط_بروبيرتي": "gdstk.Label.set_property",
    "جدستك_لابيل_ضبط_جدس_بروبيرتي": "gdstk.Label.set_gds_property",
    "جدستك_ليبراري": "gdstk.Library",
    "جدستك_ليبراري_أضف": "gdstk.Library.add",
    "جدستك_ليبراري_احذف": "gdstk.Library.remove",
    "جدستك_ليبراري_احذف_بروبيرتي": "gdstk.Library.delete_property",
    "جدستك_ليبراري_اكتب_جدس": "gdstk.Library.write_gds",
    "جدستك_ليبراري_اكتب_وس": "gdstk.Library.write_oas",
    "جدستك_ليبراري_توب_ليفيل": "gdstk.Library.top_level",
    "جدستك_ليبراري_جديد_سيل": "gdstk.Library.new_cell",
    "جدستك_ليبراري_جلب_بروبيرتي": "gdstk.Library.get_property",
    "جدستك_ليبراري_ريبلاك": "gdstk.Library.replace",
    "جدستك_ليبراري_ريماب": "gdstk.Library.remap",
    "جدستك_ليبراري_رينام_سيل": "gdstk.Library.rename_cell",
    "جدستك_ليبراري_ضبط_بروبيرتي": "gdstk.Library.set_property",
    "جدستك_ليبراري_ليرس_اند_تيكستيبيس": "gdstk.Library.layers_and_texttypes",
    "جدستك_ليبراري_ليرس_اند_داتاتيبيس": "gdstk.Library.layers_and_datatypes",
}

GDSTK_CONSTS = {
}

IMPORT_MODULES = ['gdstk']
IMPORT_CHECK = r"(?<![\w.])(?:gdstk)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GDSTK_HELP = [
    "# gdstk - مكتبة gdstk للغة APL",
]

_GDSTK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _gdstk_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GDSTK_CONSTS:
        return GDSTK_CONSTS[word]
    if word in GDSTK_FUNCS:
        return GDSTK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GDSTK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GDSTK_TOKEN.sub(_gdstk_replace, text)
