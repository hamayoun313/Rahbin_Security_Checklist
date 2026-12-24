# Contribution and release / مشارکت و نشر نسخه

## English

**Proposing a change**

1. Describe the change, the reason, the affected control IDs and the source.
2. Write English and Dari together with the same meaning. Keep existing IDs.
3. For each new control, propose a baseline and a rationale. High and Critical controls need implementation requirements plus positive and negative tests.
4. Run both checks listed in the [README](../README.md) and add a changelog entry.

**Releasing**

Only the CTO approves a release and the control baselines. Before release:

- every module in the release is written, and every baseline is approved;
- a fluent Dari reader has compared both languages, and the result is recorded in [release checks](../references/release-checks.md);
- every source in the [source map](../references/source-map.md) has been checked, with version and date;
- the agent scenarios in [tests](../tests/agent-scenarios.md) have been run and recorded;
- the company, owner and repository placeholders are replaced;
- `python3 tools/validate_framework.py --release` passes.

## دری

**پیشنهاد تغییر**

1. تغییر، دلیل، شناسهٔ کنترول‌های مرتبط و منبع را توضیح دهید.
2. انگلیسی و دری را با معنای یکسان در کنار هم بنویسید. شناسه‌های موجود را حفظ کنید.
3. برای هر کنترول جدید، سطح پایه و دلیل آن را پیشنهاد کنید. کنترول‌های زیاد (High) و حیاتی (Critical) به شرایط تطبیق و آزمایش‌های مثبت و منفی نیاز دارند.
4. هر دو آزمایش ذکرشده در [README](../README.md) را اجرا کنید و تغییر را در فهرست تغییرات بنویسید.

**نشر نسخه**

تنها CTO نشر نسخه و سطح پایهٔ کنترول‌ها را تأیید می‌کند. پیش از نشر:

- همهٔ معیارهای آن نسخه نوشته و همهٔ سطوح پایه تأیید شده باشند؛
- یک خوانندهٔ مسلط به دری هر دو زبان را مقایسه کرده باشد و نتیجه در [بررسی‌های نشر](../references/release-checks.md) ثبت شده باشد؛
- همهٔ منابع [نقشهٔ منابع](../references/source-map.md) با نسخه و تاریخ بررسی شده باشند؛
- سناریوهای ایجنت در [آزمایش‌ها](../tests/agent-scenarios.md) اجرا و ثبت شده باشند؛
- نام شرکت، مالک و مخزن جایگزین شده باشند؛
- دستور `python3 tools/validate_framework.py --release` موفق شود.
