<div align="center" dir="rtl">

<img src="./assets/banner.jpg" alt="skill-forge-ai banner" width="100%" />

# skill-forge-ai

**من Starlake — مصنع تصميم وبناء وفحص (5 مرات) وأخذ نسخ احتياطية ومقارنة وتوليد برومبتات Nano Banana لأي مهارة ذكاء اصطناعي بدون أخطاء.**

[English](./README.md) · [العربية](./README.ar.md)

[![GitHub Stars](https://img.shields.io/github/stars/mrxmrx-gsheu3/skill-forge-ai?style=for-the-badge&color=F59E0B&labelColor=09090B)](https://github.com/mrxmrx-gsheu3/skill-forge-ai/stargazers)
[![Self Audit](https://img.shields.io/badge/5--Pass_Audit-100%2F100-22C55E?style=for-the-badge&labelColor=09090B)](#الفحص-الخماسي-الآلي)
[![License: MIT](https://img.shields.io/badge/License-MIT-white?style=for-the-badge&labelColor=09090B)](./LICENSE)

</div>

---

<div dir="rtl">

## الفحص الخماسي الآلي (5-Pass Audit)

1. **الهيكل و YAML Frontmatter:** يتأكد من وجود الملفات الأساسية وصحة `SKILL.md`.
2. **صحة أكواد Python و JSON:** يفحص كل ملف قبل النشر للتأكد من صفر أخطاء.
3. **حارس الأسرار والأمن:** يمسك أي مفتاح API أو توكن منسي بالغلط.
4. **سلامة الروابط والصور:** يتأكد إن كل رابط `./` وصورة موجودة فعلاً.
5. **كفاءة التوكنات ووضع السحابة:** يقيّم حجم `SKILL.md` ووجود وضع Fallback لتطبيقات الشات.

</div>

---

<p align="center">
  <img src="./assets/architecture.jpg" alt="pipeline" width="100%" />
</p>

<p align="center">
  <img src="./assets/preview.jpg" alt="studio preview" width="100%" />
</p>

---

<div dir="rtl">

## التشغيل على Termux
</div>

```bash
pkg update -y && pkg install -y python git && git clone https://github.com/mrxmrx-gsheu3/skill-forge-ai.git && cd skill-forge-ai && bash termux_run.sh
```

<div dir="rtl">

## تشغيل واجهة Forge Studio
</div>

```bash
python3 scripts/forge_studio.py
```

<div dir="rtl">

ثم افتح **`http://127.0.0.1:8799`** في المتصفح.

© 2026 Starlake · لا تنسَ دعم المستودع بـ **نجمة ⭐**!
</div>
