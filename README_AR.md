# Human-Crafted Web Design

**استوديو تصميم وهندسة واجهات يعمل بنظام وكلاء ذكاء اصطناعي متخصصين.**  
[الموقع الرسمي](https://abdomen17829.github.io/human-crafted-web-design/) · [مستودع GitHub](https://github.com/Abdomen17829/human-crafted-web-design)  
استراتيجية المنتج · التوجيه الفني · UX · أنظمة التصميم · الأنيميشن · 3D · Frontend · إمكانية الوصول · الاختبارات

[![Quality audit](https://github.com/Abdomen17829/human-crafted-web-design/actions/workflows/quality.yml/badge.svg)](https://github.com/Abdomen17829/human-crafted-web-design/actions/workflows/quality.yml)
[![Stars](https://img.shields.io/github/stars/Abdomen17829/human-crafted-web-design?style=social)](https://github.com/Abdomen17829/human-crafted-web-design/stargazers)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

> صمّم برؤية واضحة. خلّي المتخصصين ينفّذوا. وسلّم نتيجة عليها دليل.

**Human-Crafted Web Design 3.1** لم تعد مجرد Prompt واحد؛ أصبحت نظامًا منسقًا لوكلاء التصميم والهندسة، يحوّل فكرة المنتج إلى بحث ومراجع، واتجاه بصري مميز، وتجربة استخدام، ونظام تصميم، وأنيميشن هادف، وتنفيذ Frontend، واختبارات حقيقية.

المشروع لا يحاول إخفاء استخدام الذكاء الاصطناعي أو خداع كواشفه. هو يعالج الأسباب اللي بتطلع مواقع نمطية: ضعف فهم المنتج، الاعتماد على القوالب الافتراضية، تكرار التكوينات، المحتوى الوهمي، الحركة الزخرفية، العناصر غير المتاحة، وعدم اختبار الموقع.

## إيه الجديد في الإصدار 3.0؟

- **Creative Technical Director:** وكيل رئيسي يخطط الشغل ويوزع المهام ويراجع النتائج ويتحمل مسؤولية التسليم.
- **9 وكلاء متخصصين:** استراتيجية المنتج، البحث، التوجيه الفني، UX، الأنيميشن، هندسة الواجهة، التطوير الإبداعي و3D، إمكانية الوصول، وضمان الجودة.
- **12 مهارة مدمجة:** كل مهارة متخصصة في مرحلة ويمكن تحميلها منفصلة بدل ما نحشر كل التعليمات في ملف ضخم.
- **تعريفات أصلية للوكلاء:** ملفات Codex بصيغة TOML وClaude Code وOpenCode بصيغة Markdown، مع طريقة عمل بديلة للمنصات التي لا تدعم Subagents.
- **مراجع بحثية وتقنية:** أنظمة تصميم، Frontend، أنيميشن، Three.js، وإدارة مصادر الصور والأصول والتراخيص.
- **نظام Motion متكامل:** اختيار التقنية المناسبة، الأنيميشن، التفاعلات، تنظيف الموارد، ودعم Reduced Motion.
- **اختبارات وجودة:** تقييم من 100 نقطة، عيوب حرجة توقف التسليم، وفحص HTML ثابت وأدلة اختبار المتصفح.
- **5 مواقع Showcase:** تجارب منفصلة لكل منها هوية ومجال مختلف.

## التثبيت

### تثبيت المهارة الرئيسية

يتطلب Node.js 22.20 أو أحدث لتشغيل أداة skills:

    npx skills add Abdomen17829/human-crafted-web-design --skill human-crafted-web-design

بعد تثبيت المهارة الرئيسية بأداة skills، شغّل سكريبت التثبيت من مكانها لتصدير المهارات الـ12 وتعريفات الوكلاء. لـCodex: python .agents/skills/human-crafted-web-design/scripts/install.py --target . --platform codex. لـClaude Code: python .claude/skills/human-crafted-web-design/scripts/install.py --target . --platform claude. ولـOpenCode: python .opencode/skills/human-crafted-web-design/scripts/install.py --target . --platform opencode.

### تثبيت الاستوديو كاملًا مع الوكلاء والمهارات الفرعية

بعد استنساخ المستودع أو تنزيله، شغّل الأمر من جذر المشروع:

    python human-crafted-web-design/scripts/install.py --target . --platform all

سيثبت المهارة الرئيسية والـ12 مهارة الفرعية داخل .agents/skills/ لـCodex و.claude/skills/ لـClaude Code و.opencode/skills/ لـOpenCode. كما سيضيف 9 وكلاء أصليين لكل منصة داخل .codex/agents/ و.claude/agents/ و.opencode/agents/.

الملفات الموجودة مسبقًا لن يتم استبدالها افتراضيًا. استخدم --force فقط لما تكون قاصد تحديث النسخ الموجودة. بعد التثبيت أعد تحميل أداة البرمجة.

تقدر تثبت تعريفات منصة واحدة فقط:

    python human-crafted-web-design/scripts/install.py --target . --platform codex
    python human-crafted-web-design/scripts/install.py --target . --platform claude
    python human-crafted-web-design/scripts/install.py --target . --platform opencode

استخدم `--platform both` لتثبيت Codex وClaude Code فقط، أو `--platform all` للمنصات الثلاث. OpenCode يقرأ الوكلاء من `.opencode/agents/` والمهارات من `.opencode/skills/`. لم نفرض موديلًا؛ وكلاء OpenCode يرثون موديل الجلسة. راجع [توثيق OpenCode Agents](https://opencode.ai/docs/agents) و[Skills](https://opencode.ai/docs/skills).

لا يوجد نموذج ذكاء اصطناعي مفروض؛ كل وكيل يرث إعدادات المنصة المستخدمة. والمهارة الرئيسية تظل شغالة حتى لو المنصة لا تدعم تشغيل الوكلاء، حيث تنفّذ الأدوار بالتتابع.

## المهارات الـ12 المدمجة

| المهارة | الوظيفة |
|---|---|
| product-discovery | فهم المنتج والجمهور والمهام والقيود |
| reference-research | البحث ومراجعة المصادر والـAPIs والتراخيص |
| art-direction | الاتجاه البصري والتكوين والخطوط والألوان |
| ux-architecture | هيكلة الصفحات والرحلات والنماذج والحالات |
| design-systems | Design Tokens والمكونات وقواعد التجاوب |
| motion-animation | الأنيميشن والتفاعلات والـReduced Motion |
| creative-development-3d | SVG وCanvas وWebGL وThree.js |
| frontend-engineering | HTML وCSS وReact وNext.js والتنفيذ |
| content-and-assets | الكتابة والأصول البصرية والخطوط والتراخيص |
| accessibility-localization | WCAG وKeyboard وRTL والتعريب |
| performance-optimization | الأداء والصور وJavaScript وCore Web Vitals |
| browser-qa-review | اختبارات المتصفح والتجاوب والوظائف |

## الوكلاء المتخصصون

| الوكيل | مسؤوليته |
|---|---|
| Product Strategist | فهم المنتج والجمهور وأهداف المستخدم |
| Reference Researcher | بحث المواقع والمراجع والتقنيات الحالية |
| Art Director | ابتكار الاتجاه البصري ومراجعة جودة التصميم |
| UX Architect | تنظيم الصفحات والرحلات والحالات |
| Motion Designer | تصميم نظام الحركة والأنيميشن |
| Frontend Engineer | تنفيذ الواجهة في التقنية الموجودة |
| Creative Developer | تطوير الرسوم التفاعلية و3D |
| Accessibility Auditor | مراجعة الوصول ولوحة المفاتيح وRTL |
| QA Engineer | اختبار الموقع فعليًا على أحجام وأجهزة مختلفة |

الوكلاء لا يعملون كلهم في كل مهمة. يتم اختيار المتخصصين المناسبين فقط، ويمكن تشغيل البحث والمراجعة بالتوازي، مع تجنب تعديل أكثر من وكيل لنفس الملفات في الوقت نفسه. ولو المنصة لا تدعم الوكلاء، يتم تنفيذ الأدوار بالتتابع بدون ادعاء تشغيل وكلاء منفصلين.

## مراحل العمل

1. فحص المشروع والتقنيات الحالية.
2. فهم المنتج والمستخدم والمحتوى.
3. البحث في 3–6 مراجع مناسبة.
4. اقتراح اتجاهين أو ثلاثة واختيار الأنسب.
5. تصميم UX والصفحات والحالات.
6. بناء Design Tokens ونظام المكونات.
7. تخطيط الأنيميشن والرسوم و3D عند الحاجة.
8. تنفيذ الواجهة.
9. مراجعة التصميم وإمكانية الوصول واختبارات المتصفح.
10. تقييم الجودة وتسليم موثق.

## معرض المواقع

![Five project previews: FORM / 01, ARCA, STRATA, CIRCA, and KŌRA](docs/assets/showcase-preview.svg)

| المشروع | المجال | ما يوضحه |
|---|---|---|
| [ARCA](showcase/sites/arca/) | عمارة / تحرير | الخطوط والتكوين والمساحات |
| [MIZAN](showcase/sites/mizan/) | متجر عربي / RTL | تجربة عربية وفلاتر وسلة |
| [STRATA](showcase/sites/strata/) | SaaS / تحليلات | البيانات والرسوم ولوحات التحكم |
| [CIRCA](showcase/sites/circa/) | ثقافة / تجريبي | الخطوط التعبيرية والفعاليات |
| [KŌRA](showcase/sites/kora/) | منتج / صناعي | سرد المنتج ومجسم CSS تفاعلي |

لتشغيل المعرض محليًا:

    python -m http.server 8000

ثم افتح http://localhost:8000/showcase/.

## أدوات فحص الجودة

يتطلب Python 3.10 أو أحدث ولا يحتاج إلى مكتبات خارجية:

    python human-crafted-web-design/scripts/quality_audit.py showcase
    python human-crafted-web-design/scripts/quality_audit.py showcase --json
    python human-crafted-web-design/scripts/validate_skill_pack.py

الفحص الثابت لا يغني عن اختبار المتصفح ولوحة المفاتيح وقارئات الشاشة والأداء والمراجعة البشرية.

## المراجع والتوثيق

- [نظام تنسيق الوكلاء](human-crafted-web-design/references/AGENT_ORCHESTRATION.md)
- [منهجية البحث](human-crafted-web-design/references/REFERENCE_RESEARCH.md)
- [التوجيه الفني](human-crafted-web-design/references/ART_DIRECTION.md)
- [أنماط UX](human-crafted-web-design/references/UX_PATTERNS.md)
- [أنظمة التصميم](human-crafted-web-design/references/DESIGN_SYSTEMS.md)
- [الحركة والأنيميشن](human-crafted-web-design/references/MOTION_CRAFT.md)
- [هندسة أنظمة الحركة](human-crafted-web-design/references/MOTION_SYSTEMS.md)
- [الأصول البصرية والتراخيص](human-crafted-web-design/references/ASSET_PIPELINE.md)
- [هندسة Frontend](human-crafted-web-design/references/FRONTEND_ENGINEERING.md)
- [تقييم الجودة](human-crafted-web-design/references/QUALITY_GATE.md)
- [كتالوج الموارد](human-crafted-web-design/references/RESOURCE_CATALOG.md)
- [خريطة التقنيات الحديثة](human-crafted-web-design/references/TECHNOLOGY_RADAR.md)
- [أساس البحث والمصادر](human-crafted-web-design/references/RESEARCH_BASIS.md)

## الموقع الرسمي

الموقع العام منشور من مجلد website/، ويضم الصفحة الرئيسية بالإنجليزية والعربية، ودليل الوكلاء، ومكتبة المهارات، ومكتبة مراجع قابلة للبحث، ودليل التثبيت، مع الحفاظ على معرض المواقع القديم تحت /showcase/. التفاصيل في [توثيق الموقع](docs/WEBSITE.md).

## المبادئ

1. القرارات البصرية نابعة من طبيعة المنتج.
2. نستفيد من مبادئ المراجع ولا نقلّد مواقعها أو أصولها.
3. نكتب محتوى صادقًا قبل تجميل الواجهة.
4. كل عنصر تفاعلي ظاهر لازم يؤدي وظيفة حقيقية.
5. التجاوب وإمكانية الوصول والأداء جزء من التصميم.
6. الحركة لها غرض وتحترم إعدادات تقليل الحركة.
7. نتائج الوكلاء لازم تكون مدعومة بأدلة، والوكيل الرئيسي مسؤول عن التسليم.
8. نوثق ما تم اختباره وما لم يتم اختباره.

## المساهمة والترخيص

المساهمات مرحب بها. راجع [CONTRIBUTING.md](CONTRIBUTING.md). الترخيص MIT — راجع [LICENSE](LICENSE).

---

تم التطوير بواسطة [Abdo](https://github.com/Abdomen17829).
