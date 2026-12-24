# Finding approval / تأیید یافته‌ها

## English

1. Present the complete audit. List each finding by ID, proposed fix, side effects and tests. Then show this short list, with the IDs in each group:
   - **Urgent:** an exposed credential that may be live, signs of active exploitation, or a Critical weakness that untrusted users can reach in a live system.
   - **Fix next:** the other Critical and High findings.
   - **Needs a number:** a finding whose fix needs a missing limit, role or policy. Say which group it would otherwise join. Do not invent the value.
   - **Later:** Medium and Low findings, and any finding whose severity is still `pending`.
2. Ask the responsible project developer to approve, reject or defer findings. They may name each ID, for example: "Approve FND-0001 and FND-0003. Defer FND-0002." They may also name one group from the list just shown, for example: "Start with Urgent. Go ahead."
3. Accept only a direct reply in the working session. "Approve all" and "fix everything" are not enough; ask for the IDs or for one named group. If the reply names a group, repeat only the IDs in that group and wait. The group is approved only after the developer confirms those IDs, for example with "yes". If the reply is unclear, the finding stays `proposed`. A finding in "Needs a number" stays unapproved for fixing until the missing value is given and that finding is approved.
4. Copy the decision into an [approval record](../templates/approval-record.json) with the approver, date, scope and exact words. For a group confirmation, `exact_words` holds the group request and the confirmation, and `scope` names the confirmed finding IDs. The record is a log. It never replaces the reply.
5. If a fix depends on another finding, get approval for both first.
6. Fix only the confirmed group. When that group is done, stop and ask before the next group.
7. In a new session, ask again about any approved finding that is not yet implemented.
8. If the scope of a fix changes, ask again.

**Emergency fix.** Allowed before the audit is complete only for an urgent finding, with `emergency_fix` set to true and its own approval. Make only the smallest change that contains the risk. Credential rotation, production changes and external contact each need separate approval. Then resume the audit.

**Critical exception.** Disabling a critical protection needs:

- approval from the responsible project developer;
- approval from a second named person who did not request it. The CTO names eligible people; otherwise the CTO is the second approver. If the CTO is also the responsible project developer, another named person is needed;
- notice to the CTO of every approval, renewal and expiry;
- a reason, scope, expiry date, review date and any compensating measures.

The second approver confirms outside the agent. Record where that confirmation is kept; a person checks it before merge or release. An exception with one approval is not in force. At expiry it becomes `expired` and the control is noncompliant. Never renew it automatically. A group confirmation does not replace the second person.

## دری

1. بررسی کامل را ارائه کنید. هر یافته با شناسه، اصلاح پیشنهادی، اثرات جانبی و آزمایش‌ها فهرست شود. سپس این فهرست کوتاه را با شناسه‌های هر گروه نشان دهید:
   - **عاجل:** اعتبارنامهٔ افشاشده‌ای که ممکن است فعال باشد، نشانه‌های سوءاستفادهٔ جاری، یا ضعف حیاتی قابل دسترس برای کاربران غیرقابل اعتماد در سیستم زنده.
   - **اصلاح بعدی:** دیگر یافته‌های حیاتی و زیاد.
   - **نیاز به مقدار:** یافته‌ای که اصلاح آن به محدودیت، نقش یا پالیسی نامعلوم نیاز دارد. بگویید در غیر آن به کدام گروه می‌رفت. مقدار را از خود نسازید.
   - **بعداً:** یافته‌های متوسط و کم، و هر یافته‌ای که شدت آن هنوز `pending` است.
2. از توسعه‌دهندهٔ مسئول بخواهید یافته‌ها را تأیید، رد یا به تعویق بیندازد. او می‌تواند هر شناسه را بنویسد، مثلاً: «FND-0001 و FND-0003 تأیید است. FND-0002 به تعویق بیفتد.» همچنین می‌تواند یک گروه از همان فهرست را نام ببرد، مثلاً: «از عاجل آغاز کن. ادامه بده.»
3. تنها پاسخ مستقیم در گفتگو را بپذیرید. «همه را تأیید کن» و «همه را اصلاح کن» کافی نیست؛ شناسه‌ها یا یک گروه نام‌برده را بپرسید. اگر پاسخ یک گروه را نام ببرد، تنها شناسه‌های همان گروه را تکرار کنید و صبر کنید. گروه تنها پس از تأیید آن شناسه‌ها توسط توسعه‌دهنده، مثلاً با «بله»، تأیید می‌شود. اگر پاسخ روشن نیست، یافته در وضعیت `proposed` می‌ماند. یافتهٔ گروه «نیاز به مقدار» تا دادن مقدار نامعلوم و تأیید همان یافته، برای اصلاح تأییدشده نیست.
4. تصمیم را با نام تأییدکننده، تاریخ، محدوده و عین عبارت در [ثبت تأیید](../templates/approval-record.json) بنویسید. برای تأیید گروه، `exact_words` درخواست گروه و تأیید را نگه می‌دارد و `scope` شناسه‌های تأییدشده را نام می‌برد. این ثبت تنها یادداشت است و جای پاسخ را نمی‌گیرد.
5. اگر یک اصلاح به یافتهٔ دیگری وابسته است، نخست تأیید هر دو را بگیرید.
6. تنها گروه تأییدشده را اصلاح کنید. پس از پایان آن گروه توقف کنید و پیش از گروه بعدی بپرسید.
7. در گفتگوی جدید، دربارهٔ هر یافتهٔ تأییدشده‌ای که هنوز تطبیق نشده دوباره بپرسید.
8. اگر محدودهٔ اصلاح تغییر کرد، دوباره بپرسید.

**اصلاح اضطراری.** پیش از تکمیل بررسی، تنها برای یافتهٔ عاجل و با تأیید جداگانه مجاز است و `emergency_fix` باید true باشد. تنها کوچک‌ترین تغییری را انجام دهید که خطر را مهار کند. تعویض اعتبارنامه، تغییر محیط اصلی و تماس بیرونی هر کدام تأیید جداگانه می‌خواهد. سپس بررسی را ادامه دهید.

**استثنای حیاتی.** غیرفعال‌کردن محافظت حیاتی به موارد زیر نیاز دارد:

- تأیید توسعه‌دهندهٔ مسئول؛
- تأیید شخص دوم مشخصی که خودش استثنا را درخواست نکرده باشد. CTO اشخاص واجد شرایط را تعیین می‌کند؛ در غیر آن خود CTO تأییدکنندهٔ دوم است. اگر CTO خودش توسعه‌دهندهٔ مسئول باشد، شخص مشخص دیگری لازم است؛
- اطلاع‌دادن هر تأیید، تمدید و انقضا به CTO؛
- دلیل، محدوده، تاریخ انقضا، تاریخ مرور و تدابیر جبرانی.

تأییدکنندهٔ دوم خارج از ایجنت تأیید می‌کند. محل نگهداری آن تأیید را ثبت کنید؛ یک شخص پیش از merge یا نشر آن را بررسی می‌کند. استثنا با یک تأیید معتبر نیست. پس از انقضا وضعیت آن `expired` و کنترول noncompliant می‌شود. هرگز آن را خودکار تمدید نکنید. تأیید گروه جای شخص دوم را نمی‌گیرد.
