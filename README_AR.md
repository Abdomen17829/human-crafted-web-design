# Human-Crafted Web Design

**مهارة تصميم وتطوير لوكلاء البرمجة بالذكاء الاصطناعي.**  
التوجيه الفني · أنظمة UX · الحركة · هندسة الواجهات · اختبارات المتصفح

[![Quality audit](https://github.com/Abdomen17829/human-crafted-web-design/actions/workflows/quality.yml/badge.svg)](https://github.com/Abdomen17829/human-crafted-web-design/actions/workflows/quality.yml)
[![Stars](https://img.shields.io/github/stars/Abdomen17829/human-crafted-web-design?style=social)](https://github.com/Abdomen17829/human-crafted-web-design/stargazers)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

> صمّم بوجهة نظر واضحة. وسلّم نتيجة عليها دليل.

Human-Crafted Web Design تحوّل موجز المنتج إلى اتجاه بصري متماسك، وتجربة استخدام مفهومة، وتنفيذ فعلي، وتسليم يمكن التحقق منه.

المشروع لا يحاول إخفاء استخدام الذكاء الاصطناعي أو خداع كواشفه. هو يعالج أسباب الواجهات النمطية: ضعف فهم المنتج، والاعتماد على الإعدادات الافتراضية، وتكرار التكوينات، والنصوص الوهمية، والحركة الزخرفية، والعناصر التي لا تعمل.

## ماذا تتضمن المهارة؟

- **Art Direction:** ابتكار اتجاهات بصرية نابعة من المنتج والجمهور والمحتوى.
- **UX Patterns:** اختيار أنماط الاستخدام حسب مهمة المستخدم، لا حسب الترند.
- **Motion Craft:** حركة لها غرض مع مراعاة الأداء وتقليل الحركة.
- **Frontend Engineering:** إرشادات عملية لـ HTML وCSS وReact وNext.js والأصول والأداء.
- **Quality Gate:** تقييم موزون من 100 نقطة مع عيوب حرجة لا يمكن إخفاؤها بالمتوسط.
- **Research Library:** مراجع للتصميم وأنظمة الواجهات والحركة و3D والجرافيك والأيقونات والخطوط.
- **Static Audit:** أداة Python بلا اعتماديات لفحص مشكلات HTML والروابط والحقول وإمكانية الوصول الشائعة.
- **Showcase:** خمس تجارب مواقع مستقلة بأساليب بصرية وتفاعلية مختلفة.

## استكشف المواقع التجريبية

| المشروع | المجال | ما يوضحه |
|---|---|---|
| [ARCA](showcase/sites/arca/) | عمارة / تحرير | الخطوط الهادئة والتكوين والمساحات |
| [MIZAN](showcase/sites/mizan/) | متجر عربي / RTL | تجربة عربية أولًا مع الفلاتر والسلة |
| [STRATA](showcase/sites/strata/) | SaaS / تحليلات | كثافة المعلومات والرسوم ولوحات التحكم |
| [CIRCA](showcase/sites/circa/) | ثقافة / تجريبي | الخطوط التعبيرية واكتشاف الفعاليات |
| [KŌRA](showcase/sites/kora/) | منتج / صناعي | سرد المنتج ومجسم CSS تفاعلي |

شغّل المعرض محليًا باستخدام:

```bash
python -m http.server 8000
```

ثم افتح `http://localhost:8000/showcase/`.

## تثبيت المهارة

انسخ مجلد `human-crafted-web-design/` بالكامل إلى مجلد المهارات الذي يستخدمه وكيل البرمجة. أمثلة:

```text
.agents/skills/human-crafted-web-design/
.claude/skills/human-crafted-web-design/
```

لا تنقل ملف `SKILL.md` وحده؛ المراجع والسكريبتات والقوالب جزء من المهارة.

### مثال للاستخدام

> استخدم مهارة human-crafted-web-design. افحص المشروع أولًا، واكتب موجز تصميم مختصرًا، وقارن بين اتجاهين بصريين، ثم نفّذ الاتجاه المختار وشغّل تدقيق الجودة واختبارات المتصفح.

## تشغيل فحص الجودة

يتطلب Python 3.10 أو أحدث، ولا يحتاج إلى تثبيت مكتبات خارجية:

```bash
python human-crafted-web-design/scripts/quality_audit.py showcase
python human-crafted-web-design/scripts/quality_audit.py showcase --json
```

هذا فحص ثابت سريع، ولا يغني عن اختبارات المتصفح ولوحة المفاتيح وقارئات الشاشة والأداء.

## مبادئ المشروع

1. اجعل القرارات البصرية خاصة بالمنتج.
2. استعِر مبادئ المراجع لا مظهرها السطحي.
3. قدّم محتوى مفيدًا على الزخارف الفارغة.
4. كل عنصر تفاعلي ظاهر يجب أن يؤدي وظيفة مفهومة.
5. إمكانية الوصول والتجاوب والأداء أجزاء من التصميم.
6. وثّق ما اختبرته وما لم تختبره.

## المساهمة والمصادر

المساهمات مرحب بها. اقرأ [دليل المساهمة](CONTRIBUTING.md) قبل فتح Pull Request.

تجد المصادر والمراجع في:
- `human-crafted-web-design/references/RESEARCH_BASIS.md`
- `human-crafted-web-design/references/RESOURCE_CATALOG.md`

المشروع يجمع ممارسات عامة من مصادر عامة، ولا ينسخ ملفات مهارات أطراف أخرى ولا يدّعي الارتباط بمؤلفيها.

## الترخيص

MIT — راجع [LICENSE](LICENSE).

لو وجدت المشروع مفيدًا، ادعمه بنجمة ⭐ وشاركه مع المطورين الذين قد يستفيدون منه.

---

صُنع بواسطة [Abdo](https://github.com/Abdomen17829).
