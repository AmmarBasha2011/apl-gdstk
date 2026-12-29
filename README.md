Last updated: 2026-12-05

# مكتبة gdstk للغة APL

مكتبة gdstk للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `gdstk`.

## التثبيت

```
عمار مكتبة تحميل gdstk
```

أو من داخل مشروعك:

```apl
استورد gdstk
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `gdstk`، فلازم تكون متسطبة:

```
pip install gdstk
```

## الكلمات اللي بتضيفها

**174 عنصراً عربياً** (الدوال: 174، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جدستك_بوليجون` | `gdstk.Polygon` | دالة |
| `جدستك_بوليجون_ابلي_ريبيتيتيون` | `gdstk.Polygon.apply_repetition` | دالة |
| `جدستك_بوليجون_احذف_بروبيرتي` | `gdstk.Polygon.delete_property` | دالة |
| `جدستك_بوليجون_احذف_جدس_بروبيرتي` | `gdstk.Polygon.delete_gds_property` | دالة |
| `جدستك_بوليجون_اري` | `gdstk.Polygon.area` | دالة |
| `جدستك_بوليجون_انسخ` | `gdstk.Polygon.copy` | دالة |
| `جدستك_بوليجون_باوندينج_بوكس` | `gdstk.Polygon.bounding_box` | دالة |
| `جدستك_بوليجون_بيريميتير` | `gdstk.Polygon.perimeter` | دالة |
| `جدستك_بوليجون_ترانسفورم` | `gdstk.Polygon.transform` | دالة |
| `جدستك_بوليجون_ترانسلات` | `gdstk.Polygon.translate` | دالة |
| `جدستك_بوليجون_جلب_بروبيرتي` | `gdstk.Polygon.get_property` | دالة |
| `جدستك_بوليجون_جلب_جدس_بروبيرتي` | `gdstk.Polygon.get_gds_property` | دالة |
| `جدستك_بوليجون_دوّر` | `gdstk.Polygon.rotate` | دالة |
| `جدستك_بوليجون_سكال` | `gdstk.Polygon.scale` | دالة |
| `جدستك_بوليجون_ضبط_بروبيرتي` | `gdstk.Polygon.set_property` | دالة |
| `جدستك_بوليجون_ضبط_جدس_بروبيرتي` | `gdstk.Polygon.set_gds_property` | دالة |
| `جدستك_بوليجون_فراكتور` | `gdstk.Polygon.fracture` | دالة |
| `جدستك_بوليجون_فيليت` | `gdstk.Polygon.fillet` | دالة |
| `جدستك_بوليجون_ميرور` | `gdstk.Polygon.mirror` | دالة |
| `جدستك_بوليجون_يحتوي` | `gdstk.Polygon.contain` | دالة |
| `جدستك_بوليجون_يحتوي_أي` | `gdstk.Polygon.contain_any` | دالة |
| `جدستك_بوليجون_يحتوي_كل` | `gdstk.Polygon.contain_all` | دالة |
| `جدستك_جدس_وريتير` | `gdstk.GdsWriter` | دالة |
| `جدستك_جدس_وريتير_أغلق` | `gdstk.GdsWriter.close` | دالة |
| `جدستك_جدس_وريتير_اكتب` | `gdstk.GdsWriter.write` | دالة |
| `جدستك_راو_سيل` | `gdstk.RawCell` | دالة |
| `جدستك_راو_سيل_ديبيندينسيس` | `gdstk.RawCell.dependencies` | دالة |
| `جدستك_روبوست_مسار` | `gdstk.RobustPath` | دالة |
| `جدستك_روبوست_مسار_إلى_بوليجونس` | `gdstk.RobustPath.to_polygons` | دالة |
| `جدستك_روبوست_مسار_ابلي_ريبيتيتيون` | `gdstk.RobustPath.apply_repetition` | دالة |
| `جدستك_روبوست_مسار_احذف_بروبيرتي` | `gdstk.RobustPath.delete_property` | دالة |
| `جدستك_روبوست_مسار_احذف_جدس_بروبيرتي` | `gdstk.RobustPath.delete_gds_property` | دالة |
| `جدستك_روبوست_مسار_ارك` | `gdstk.RobustPath.arc` | دالة |
| `جدستك_روبوست_مسار_انسخ` | `gdstk.RobustPath.copy` | دالة |
| `جدستك_روبوست_مسار_باراميتريك` | `gdstk.RobustPath.parametric` | دالة |
| `جدستك_روبوست_مسار_بوسيتيون` | `gdstk.RobustPath.position` | دالة |
| `جدستك_روبوست_مسار_بيزير` | `gdstk.RobustPath.bezier` | دالة |
| `جدستك_روبوست_مسار_ترانسلات` | `gdstk.RobustPath.translate` | دالة |
| `جدستك_روبوست_مسار_تورن` | `gdstk.RobustPath.turn` | دالة |
| `جدستك_روبوست_مسار_جرادينت` | `gdstk.RobustPath.gradient` | دالة |
| `جدستك_روبوست_مسار_جلب_بروبيرتي` | `gdstk.RobustPath.get_property` | دالة |
| `جدستك_روبوست_مسار_جلب_جدس_بروبيرتي` | `gdstk.RobustPath.get_gds_property` | دالة |
| `جدستك_روبوست_مسار_دوّر` | `gdstk.RobustPath.rotate` | دالة |
| `جدستك_روبوست_مسار_سبين` | `gdstk.RobustPath.spine` | دالة |
| `جدستك_روبوست_مسار_سكال` | `gdstk.RobustPath.scale` | دالة |
| `جدستك_روبوست_مسار_سيجمينت` | `gdstk.RobustPath.segment` | دالة |
| `جدستك_روبوست_مسار_ضبط_بروبيرتي` | `gdstk.RobustPath.set_property` | دالة |
| `جدستك_روبوست_مسار_ضبط_جدس_بروبيرتي` | `gdstk.RobustPath.set_gds_property` | دالة |
| `جدستك_روبوست_مسار_ضبط_داتاتيبيس` | `gdstk.RobustPath.set_datatypes` | دالة |
| `جدستك_روبوست_مسار_ضبط_ليرس` | `gdstk.RobustPath.set_layers` | دالة |
| `جدستك_روبوست_مسار_ضبط_نهاية` | `gdstk.RobustPath.set_ends` | دالة |
| `جدستك_روبوست_مسار_فيرتيكال` | `gdstk.RobustPath.vertical` | دالة |
| `جدستك_روبوست_مسار_كوادراتيك` | `gdstk.RobustPath.quadratic` | دالة |
| `جدستك_روبوست_مسار_كوادراتيك_سموث` | `gdstk.RobustPath.quadratic_smooth` | دالة |
| `جدستك_روبوست_مسار_كوبيك` | `gdstk.RobustPath.cubic` | دالة |
| `جدستك_روبوست_مسار_كوبيك_سموث` | `gdstk.RobustPath.cubic_smooth` | دالة |
| `جدستك_روبوست_مسار_كوماندس` | `gdstk.RobustPath.commands` | دالة |
| `جدستك_روبوست_مسار_مسار_سبينيس` | `gdstk.RobustPath.path_spines` | دالة |
| `جدستك_روبوست_مسار_ميرور` | `gdstk.RobustPath.mirror` | دالة |
| `جدستك_روبوست_مسار_هوريزونتال` | `gdstk.RobustPath.horizontal` | دالة |
| `جدستك_روبوست_مسار_وفسيتس` | `gdstk.RobustPath.offsets` | دالة |
| `جدستك_روبوست_مسار_ويدثس` | `gdstk.RobustPath.widths` | دالة |
| `جدستك_روبوست_مسار_ينتيربولاتيون` | `gdstk.RobustPath.interpolation` | دالة |
| `جدستك_ريبيتيتيون` | `gdstk.Repetition` | دالة |
| `جدستك_ريبيتيتيون_جلب_وفسيتس` | `gdstk.Repetition.get_offsets` | دالة |
| `جدستك_ريث_بيانات` | `gdstk.RaithData` | دالة |
| `جدستك_ريفيرينك` | `gdstk.Reference` | دالة |
| `جدستك_ريفيرينك_ابلي_ريبيتيتيون` | `gdstk.Reference.apply_repetition` | دالة |
| `جدستك_ريفيرينك_احذف_بروبيرتي` | `gdstk.Reference.delete_property` | دالة |
| `جدستك_ريفيرينك_احذف_جدس_بروبيرتي` | `gdstk.Reference.delete_gds_property` | دالة |
| `جدستك_ريفيرينك_انسخ` | `gdstk.Reference.copy` | دالة |
| `جدستك_ريفيرينك_باوندينج_بوكس` | `gdstk.Reference.bounding_box` | دالة |
| `جدستك_ريفيرينك_جلب_باثس` | `gdstk.Reference.get_paths` | دالة |
| `جدستك_ريفيرينك_جلب_بروبيرتي` | `gdstk.Reference.get_property` | دالة |
| `جدستك_ريفيرينك_جلب_بوليجونس` | `gdstk.Reference.get_polygons` | دالة |
| `جدستك_ريفيرينك_جلب_جدس_بروبيرتي` | `gdstk.Reference.get_gds_property` | دالة |
| `جدستك_ريفيرينك_جلب_لابيلس` | `gdstk.Reference.get_labels` | دالة |
| `جدستك_ريفيرينك_ضبط_بروبيرتي` | `gdstk.Reference.set_property` | دالة |
| `جدستك_ريفيرينك_ضبط_جدس_بروبيرتي` | `gdstk.Reference.set_gds_property` | دالة |
| `جدستك_ريفيرينك_كونفيكس_هول` | `gdstk.Reference.convex_hull` | دالة |
| `جدستك_سيل` | `gdstk.Cell` | دالة |
| `جدستك_سيل_أضف` | `gdstk.Cell.add` | دالة |
| `جدستك_سيل_احذف` | `gdstk.Cell.remove` | دالة |
| `جدستك_سيل_احذف_بروبيرتي` | `gdstk.Cell.delete_property` | دالة |
| `جدستك_سيل_اري` | `gdstk.Cell.area` | دالة |
| `جدستك_سيل_اكتب_سفج` | `gdstk.Cell.write_svg` | دالة |
| `جدستك_سيل_انسخ` | `gdstk.Cell.copy` | دالة |
| `جدستك_سيل_باوندينج_بوكس` | `gdstk.Cell.bounding_box` | دالة |
| `جدستك_سيل_جلب_باثس` | `gdstk.Cell.get_paths` | دالة |
| `جدستك_سيل_جلب_بروبيرتي` | `gdstk.Cell.get_property` | دالة |
| `جدستك_سيل_جلب_بوليجونس` | `gdstk.Cell.get_polygons` | دالة |
| `جدستك_سيل_جلب_لابيلس` | `gdstk.Cell.get_labels` | دالة |
| `جدستك_سيل_ديبيندينسيس` | `gdstk.Cell.dependencies` | دالة |
| `جدستك_سيل_ريماب` | `gdstk.Cell.remap` | دالة |
| `جدستك_سيل_سطّح` | `gdstk.Cell.flatten` | دالة |
| `جدستك_سيل_صفّي` | `gdstk.Cell.filter` | دالة |
| `جدستك_سيل_ضبط_بروبيرتي` | `gdstk.Cell.set_property` | دالة |
| `جدستك_سيل_كونفيكس_هول` | `gdstk.Cell.convex_hull` | دالة |
| `جدستك_فليكس_مسار` | `gdstk.FlexPath` | دالة |
| `جدستك_فليكس_مسار_إلى_بوليجونس` | `gdstk.FlexPath.to_polygons` | دالة |
| `جدستك_فليكس_مسار_ابلي_ريبيتيتيون` | `gdstk.FlexPath.apply_repetition` | دالة |
| `جدستك_فليكس_مسار_احذف_بروبيرتي` | `gdstk.FlexPath.delete_property` | دالة |
| `جدستك_فليكس_مسار_احذف_جدس_بروبيرتي` | `gdstk.FlexPath.delete_gds_property` | دالة |
| `جدستك_فليكس_مسار_ارك` | `gdstk.FlexPath.arc` | دالة |
| `جدستك_فليكس_مسار_انسخ` | `gdstk.FlexPath.copy` | دالة |
| `جدستك_فليكس_مسار_باراميتريك` | `gdstk.FlexPath.parametric` | دالة |
| `جدستك_فليكس_مسار_بيزير` | `gdstk.FlexPath.bezier` | دالة |
| `جدستك_فليكس_مسار_ترانسلات` | `gdstk.FlexPath.translate` | دالة |
| `جدستك_فليكس_مسار_تورن` | `gdstk.FlexPath.turn` | دالة |
| `جدستك_فليكس_مسار_جلب_بروبيرتي` | `gdstk.FlexPath.get_property` | دالة |
| `جدستك_فليكس_مسار_جلب_جدس_بروبيرتي` | `gdstk.FlexPath.get_gds_property` | دالة |
| `جدستك_فليكس_مسار_دوّر` | `gdstk.FlexPath.rotate` | دالة |
| `جدستك_فليكس_مسار_سبين` | `gdstk.FlexPath.spine` | دالة |
| `جدستك_فليكس_مسار_سكال` | `gdstk.FlexPath.scale` | دالة |
| `جدستك_فليكس_مسار_سيجمينت` | `gdstk.FlexPath.segment` | دالة |
| `جدستك_فليكس_مسار_ضبط_بروبيرتي` | `gdstk.FlexPath.set_property` | دالة |
| `جدستك_فليكس_مسار_ضبط_بيند_راديوس` | `gdstk.FlexPath.set_bend_radius` | دالة |
| `جدستك_فليكس_مسار_ضبط_بيند_فونكتيون` | `gdstk.FlexPath.set_bend_function` | دالة |
| `جدستك_فليكس_مسار_ضبط_جدس_بروبيرتي` | `gdstk.FlexPath.set_gds_property` | دالة |
| `جدستك_فليكس_مسار_ضبط_جوينس` | `gdstk.FlexPath.set_joins` | دالة |
| `جدستك_فليكس_مسار_ضبط_داتاتيبيس` | `gdstk.FlexPath.set_datatypes` | دالة |
| `جدستك_فليكس_مسار_ضبط_ليرس` | `gdstk.FlexPath.set_layers` | دالة |
| `جدستك_فليكس_مسار_ضبط_نهاية` | `gdstk.FlexPath.set_ends` | دالة |
| `جدستك_فليكس_مسار_فيرتيكال` | `gdstk.FlexPath.vertical` | دالة |
| `جدستك_فليكس_مسار_كوادراتيك` | `gdstk.FlexPath.quadratic` | دالة |
| `جدستك_فليكس_مسار_كوادراتيك_سموث` | `gdstk.FlexPath.quadratic_smooth` | دالة |
| `جدستك_فليكس_مسار_كوبيك` | `gdstk.FlexPath.cubic` | دالة |
| `جدستك_فليكس_مسار_كوبيك_سموث` | `gdstk.FlexPath.cubic_smooth` | دالة |
| `جدستك_فليكس_مسار_كوماندس` | `gdstk.FlexPath.commands` | دالة |
| `جدستك_فليكس_مسار_مسار_سبينيس` | `gdstk.FlexPath.path_spines` | دالة |
| `جدستك_فليكس_مسار_ميرور` | `gdstk.FlexPath.mirror` | دالة |
| `جدستك_فليكس_مسار_هوريزونتال` | `gdstk.FlexPath.horizontal` | دالة |
| `جدستك_فليكس_مسار_وفسيتس` | `gdstk.FlexPath.offsets` | دالة |
| `جدستك_فليكس_مسار_ويدثس` | `gdstk.FlexPath.widths` | دالة |
| `جدستك_فليكس_مسار_ينتيربولاتيون` | `gdstk.FlexPath.interpolation` | دالة |
| `جدستك_كورف` | `gdstk.Curve` | دالة |
| `جدستك_كورف_ارك` | `gdstk.Curve.arc` | دالة |
| `جدستك_كورف_باراميتريك` | `gdstk.Curve.parametric` | دالة |
| `جدستك_كورف_بوينتس` | `gdstk.Curve.points` | دالة |
| `جدستك_كورف_بيزير` | `gdstk.Curve.bezier` | دالة |
| `جدستك_كورف_تورن` | `gdstk.Curve.turn` | دالة |
| `جدستك_كورف_سيجمينت` | `gdstk.Curve.segment` | دالة |
| `جدستك_كورف_فيرتيكال` | `gdstk.Curve.vertical` | دالة |
| `جدستك_كورف_كوادراتيك` | `gdstk.Curve.quadratic` | دالة |
| `جدستك_كورف_كوادراتيك_سموث` | `gdstk.Curve.quadratic_smooth` | دالة |
| `جدستك_كورف_كوبيك` | `gdstk.Curve.cubic` | دالة |
| `جدستك_كورف_كوبيك_سموث` | `gdstk.Curve.cubic_smooth` | دالة |
| `جدستك_كورف_كوماندس` | `gdstk.Curve.commands` | دالة |
| `جدستك_كورف_هوريزونتال` | `gdstk.Curve.horizontal` | دالة |
| `جدستك_كورف_ينتيربولاتيون` | `gdstk.Curve.interpolation` | دالة |
| `جدستك_لابيل` | `gdstk.Label` | دالة |
| `جدستك_لابيل_ابلي_ريبيتيتيون` | `gdstk.Label.apply_repetition` | دالة |
| `جدستك_لابيل_احذف_بروبيرتي` | `gdstk.Label.delete_property` | دالة |
| `جدستك_لابيل_احذف_جدس_بروبيرتي` | `gdstk.Label.delete_gds_property` | دالة |
| `جدستك_لابيل_انسخ` | `gdstk.Label.copy` | دالة |
| `جدستك_لابيل_جلب_بروبيرتي` | `gdstk.Label.get_property` | دالة |
| `جدستك_لابيل_جلب_جدس_بروبيرتي` | `gdstk.Label.get_gds_property` | دالة |
| `جدستك_لابيل_ضبط_بروبيرتي` | `gdstk.Label.set_property` | دالة |
| `جدستك_لابيل_ضبط_جدس_بروبيرتي` | `gdstk.Label.set_gds_property` | دالة |
| `جدستك_ليبراري` | `gdstk.Library` | دالة |
| `جدستك_ليبراري_أضف` | `gdstk.Library.add` | دالة |
| `جدستك_ليبراري_احذف` | `gdstk.Library.remove` | دالة |
| `جدستك_ليبراري_احذف_بروبيرتي` | `gdstk.Library.delete_property` | دالة |
| `جدستك_ليبراري_اكتب_جدس` | `gdstk.Library.write_gds` | دالة |
| `جدستك_ليبراري_اكتب_وس` | `gdstk.Library.write_oas` | دالة |
| `جدستك_ليبراري_توب_ليفيل` | `gdstk.Library.top_level` | دالة |
| `جدستك_ليبراري_جديد_سيل` | `gdstk.Library.new_cell` | دالة |
| `جدستك_ليبراري_جلب_بروبيرتي` | `gdstk.Library.get_property` | دالة |
| `جدستك_ليبراري_ريبلاك` | `gdstk.Library.replace` | دالة |
| `جدستك_ليبراري_ريماب` | `gdstk.Library.remap` | دالة |
| `جدستك_ليبراري_رينام_سيل` | `gdstk.Library.rename_cell` | دالة |
| `جدستك_ليبراري_ضبط_بروبيرتي` | `gdstk.Library.set_property` | دالة |
| `جدستك_ليبراري_ليرس_اند_تيكستيبيس` | `gdstk.Library.layers_and_texttypes` | دالة |
| `جدستك_ليبراري_ليرس_اند_داتاتيبيس` | `gdstk.Library.layers_and_datatypes` | دالة |
