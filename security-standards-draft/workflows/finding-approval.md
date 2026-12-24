# Finding approval / تأیید یافته‌ها

## English

1. Present the complete audit, with each finding listed by ID, proposed fix, side effects and tests.
2. Ask the responsible project developer to approve, reject or defer each ID. Example reply: "Approve FND-0001 and FND-0003. Defer FND-0002."
3. Accept only a direct reply in the working session that names the IDs. "Fix everything" is not enough; ask for the IDs. If the reply is unclear, the finding stays `proposed`.
4. Copy the decision into an [approval record](../templates/approval-record.json) with the approver, date, scope and exact words. The record is a log. It never replaces the reply.
5. If a fix depends on another finding, get approval for both first.
6. In a new session, ask again about any approved finding that is not yet implemented.
7. If the scope of a fix changes, ask again.

**Emergency fix.** Allowed before the audit is complete only for an urgent finding, with `emergency_fix` set to true and its own approval. Make only the smallest change that contains the risk. Credential rotation, production changes and external contact each need separate approval. Then resume the audit.

**Critical exception.** Disabling a critical protection needs:

- approval from the responsible project developer;
- approval from a second named person who did not request it. The CTO names eligible people; otherwise the CTO is the second approver. If the CTO is also the responsible project developer, another named person is needed;
- notice to the CTO of every approval, renewal and expiry;
- a reason, scope, expiry date, review date and any compensating measures.

The second approver confirms outside the agent. Record where that confirmation is kept; a person checks it before merge or release. An exception with one approval is not in force. At expiry it becomes `expired` and the control is noncompliant. Never renew it automatically.

## دری

1. بررسی کامل را ارائه کنید. هر یافته با شناسه، اصلاح پیشنهادی، اثرات جانبی و آزمایش‌ها فهرست شود.
2. از توسعه‌دهندهٔ مسئول بخواهید هر شناسه را تأیید، رد یا به تعویق بیندازد. نمونهٔ پاسخ: «FND-0001 و FND-0003 تأیید است. FND-0002 به تعویق بیفتد.»
3. تنها پاسخ مستقیم در گفتگو را که شناسه‌ها را ذکر کند بپذیرید. «همه را اصلاح کن» کافی نیست؛ شناسه‌ها را بپرسید. اگر پاسخ روشن نیست، یافته در وضعیت `proposed` می‌ماند.
4. تصمیم را با نام تأییدکننده، تاریخ، محدوده و عین عبارت در [ثبت تأیید](../templates/approval-record.json) بنویسید. این ثبت تنها یادداشت است و جای پاسخ را نمی‌گیرد.
5. اگر یک اصلاح به یافتهٔ دیگری وابسته است، نخست تأیید هر دو را بگیرید.
6. در گفتگوی جدید، دربارهٔ هر یافتهٔ تأییدشده‌ای که هنوز تطبیق نشده دوباره بپرسید.
7. اگر محدودهٔ اصلاح تغییر کرد، دوباره بپرسید.

**اصلاح اضطراری.** پیش از تکمیل بررسی، تنها برای یافتهٔ عاجل و با تأیید جداگانه مجاز است و `emergency_fix` باید true باشد. تنها کوچک‌ترین تغییری را انجام دهید که خطر را مهار کند. تعویض اعتبارنامه، تغییر محیط اصلی و تماس بیرونی هر کدام تأیید جداگانه می‌خواهد. سپس بررسی را ادامه دهید.

**استثنای حیاتی.** غیرفعال‌کردن محافظت حیاتی به موارد زیر نیاز دارد:

- تأیید توسعه‌دهندهٔ مسئول؛
- تأیید شخص دوم مشخصی که خودش استثنا را درخواست نکرده باشد. CTO اشخاص واجد شرایط را تعیین می‌کند؛ در غیر آن خود CTO تأییدکنندهٔ دوم است. اگر CTO خودش توسعه‌دهندهٔ مسئول باشد، شخص مشخص دیگری لازم است؛
- اطلاع‌دادن هر تأیید، تمدید و انقضا به CTO؛
- دلیل، محدوده، تاریخ انقضا، تاریخ مرور و تدابیر جبرانی.

تأییدکنندهٔ دوم خارج از ایجنت تأیید می‌کند. محل نگهداری آن تأیید را ثبت کنید؛ یک شخص پیش از merge یا نشر آن را بررسی می‌کند. استثنا با یک تأیید معتبر نیست. پس از انقضا وضعیت آن `expired` و کنترول noncompliant می‌شود. هرگز آن را خودکار تمدید نکنید.
