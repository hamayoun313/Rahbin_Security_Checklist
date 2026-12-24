# Severity scoring / نمره‌دهی شدت خطر

## English

A finding's severity measures the actual weakness found. A control's baseline measures how important the control is. Keep them separate.

**1. CVSS v4.0.** Use it when evidence supports the metrics. Record the version, full vector, score, label and rationale. In the rationale, name the metric groups used: CVSS-B (base only), CVSS-BT (with threat), CVSS-BE (with environment) or CVSS-BTE (all three). Calculate the score with an approved CVSS v4.0 calculator; the framework's validator checks the vector's shape and the label but does not calculate the score.

| Score | Label |
|---|---|
| 0.0 | None |
| 0.1–3.9 | Low |
| 4.0–6.9 | Medium |
| 7.0–8.9 | High |
| 9.0–10.0 | Critical |

**2. Risk matrix.** Use it when CVSS does not fit, such as a missing process. Score = likelihood × impact.

| Value | Likelihood | Impact |
|---|---|---|
| 1 | Rare | Negligible |
| 2 | Unlikely | Minor |
| 3 | Possible | Moderate |
| 4 | Likely | Major |
| 5 | Almost certain | Severe |

Labels: 1–4 Low, 5–9 Medium, 10–16 High, 17–25 Critical. Consider confidentiality, integrity, availability, safety, privacy, money and operations. Record your assumptions.

**3. Pending.** If the evidence is not enough, use `pending` with a reason. Do not use 0 or guess.

**Exposure and proof.** Base the score on whether the weakness can be reached, whether an attacker can control it and what they would gain. If an answer is `unknown`, say so in the rationale; use `pending` when it prevents a fair score. Record `code_only` proof in the rationale, and do not raise or lower the score just because of it.

Never compare a CVSS score with a matrix score. Record business priority separately.

## دری

شدت یافته، ضعف واقعی پیداشده را می‌سنجد. سطح پایهٔ کنترول، اهمیت آن کنترول را نشان می‌دهد. این دو را جدا نگه دارید.

**۱. CVSS v4.0.** زمانی استفاده کنید که شواهد برای معیارهای آن کافی باشد. نسخه، بردار کامل، نمره، برچسب و دلیل را ثبت کنید. در دلیل، گروه‌های استفاده‌شده را بنویسید: CVSS-B (تنها پایه)، CVSS-BT (با تهدید)، CVSS-BE (با محیط) یا CVSS-BTE (هر سه). نمره را با ماشین‌حساب تأییدشدهٔ CVSS v4.0 محاسبه کنید؛ ابزار چارچوب شکل بردار و برچسب را بررسی می‌کند، اما نمره را محاسبه نمی‌کند. برچسب‌ها: 0.0 هیچ (None)، 0.1–3.9 کم (Low)، 4.0–6.9 متوسط (Medium)، 7.0–8.9 زیاد (High)، 9.0–10.0 حیاتی (Critical).

**۲. جدول خطر.** زمانی استفاده کنید که CVSS مناسب نیست، مثلاً نبود یک روند کاری. نمره = احتمال × تأثیر.

| مقدار | احتمال | تأثیر |
|---|---|---|
| 1 | نادر | ناچیز |
| 2 | کم‌احتمال | جزئی |
| 3 | ممکن | متوسط |
| 4 | محتمل | بزرگ |
| 5 | تقریباً حتمی | شدید |

برچسب‌ها: 1–4 کم، 5–9 متوسط، 10–16 زیاد، 17–25 حیاتی. محرمیت، درستی، دسترس‌پذیری، ایمنی، حریم خصوصی، پول و فعالیت کاری را در نظر بگیرید. فرضیه‌های خود را ثبت کنید.

**۳. در انتظار.** اگر شواهد کافی نیست، `pending` را با دلیل استفاده کنید. صفر ننویسید و حدس نزنید.

**در معرض بودن و اثبات.** نمره را بر این اساس تعیین کنید که آیا ضعف قابل دسترس است، آیا مهاجم می‌تواند آن را کنترول کند و چه به دست می‌آورد. اگر پاسخی `unknown` است، آن را در دلیل بنویسید؛ اگر مانع نمره‌دهی عادلانه می‌شود از `pending` استفاده کنید. اثبات `code_only` را در دلیل ثبت کنید و تنها به خاطر آن نمره را بالا یا پایین نبرید.

نمرهٔ CVSS را هرگز با نمرهٔ جدول خطر مقایسه نکنید. اولویت کاری را جداگانه ثبت کنید.
