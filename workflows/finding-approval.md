# Finding approval / تأیید یافته‌ها

## English

1. Present the complete audit. For each finding, show the ID, the topic in plain words, the proposed fix, the side effects and the tests. Then show the findings in these phases. Each line is the ID and the topic, for example `FND-0001 — session cookie missing Secure flag`. Do not show a bare list of IDs.
   - **Urgent:** an exposed credential that may be live, signs of active exploitation, or a Critical weakness that untrusted users can reach in a live system.
   - **Fix next:** the other Critical and High findings.
   - **Needs a value:** a finding whose fix needs a missing limit, role or policy. Ask the missing question in plain words, and name the ID and topic. Say which phase it would otherwise join. Do not invent the value.
   - **Later:** Medium and Low findings, and any finding whose severity is still `pending`.
2. Guide the developer through one phase at a time. Say which phase is next, and list that phase with each ID and topic. The developer may name one finding, one topic, or the current phase. Example replies: "Fix the login lockout topic." "Start with Urgent. Go ahead." After a phase is done, recommend the next phase and its topics. The developer may then say: "Ok, yes, go ahead with the next one."
3. Accept only a direct reply in the working session. "Approve all" and "fix everything" are not enough; ask for one finding, one topic, or the current phase. If the reply names a topic or phase, repeat only those findings, each with its ID and topic, and wait. That set is approved only after the developer confirms it, for example with "yes". If the reply is unclear, the finding stays `proposed`. A finding in "Needs a value" stays unapproved for fixing until the missing value is given and that finding is approved.
4. Before implementing a fix, explain every side effect in plain words: what will change for users, data, limits or other features. If the fix has no side effect, say so. Ask for approval of those side effects. Do not implement the fix until the developer approves the side effects. A phase approval does not replace this side-effect approval.
5. Copy the decision into an [approval record](../templates/approval-record.json) with the approver, date, scope and exact words. For a topic or phase confirmation, `exact_words` holds the developer's request and confirmation, and `scope` names each confirmed finding ID with its topic, and the approved side effects. The record is a log. It never replaces the reply.
6. If a fix depends on another finding, get approval for both first.
7. Fix only the confirmed findings. When that phase is done, stop, recommend the next phase, and wait.
8. In a new session, ask again about any approved finding that is not yet implemented.
9. If the scope of a fix or its side effects change, ask again.

**Emergency fix.** Allowed before the audit is complete only for an urgent finding, with `emergency_fix` set to true and its own approval. Make only the smallest change that contains the risk. Explain the side effects and get approval for them before that change. Credential rotation, production changes and external contact each need separate approval. Then resume the audit.

**Critical exception.** Disabling a critical protection needs:

- approval from the responsible project developer;
- approval from a second named person who did not request it. The CTO names eligible people; otherwise the CTO is the second approver. If the CTO is also the responsible project developer, another named person is needed;
- notice to the CTO of every approval, renewal and expiry;
- a reason, scope, expiry date, review date and any compensating measures.

The second approver confirms outside the agent. Record where that confirmation is kept; a person checks it before merge or release. An exception with one approval is not in force. At expiry it becomes `expired` and the control is noncompliant. Never renew it automatically. A phase confirmation does not replace the second person.

## دری

1. بررسی کامل را ارائه کنید. برای هر یافته شناسه، موضوع به زبان ساده، اصلاح پیشنهادی، اثرات جانبی و آزمایش‌ها را نشان دهید. سپس یافته‌ها را در این مرحله‌ها نشان دهید. هر سطر شناسه و موضوع است، مثلاً `FND-0001 — کوکی نشست پرچم Secure ندارد`. فهرست خالی شناسه‌ها نشان ندهید.
   - **عاجل:** اعتبارنامهٔ افشاشده‌ای که ممکن است فعال باشد، نشانه‌های سوءاستفادهٔ جاری، یا ضعف حیاتی قابل دسترس برای کاربران غیرقابل اعتماد در سیستم زنده.
   - **اصلاح بعدی:** دیگر یافته‌های حیاتی و زیاد.
   - **نیاز به مقدار:** یافته‌ای که اصلاح آن به محدودیت، نقش یا پالیسی نامعلوم نیاز دارد. پرسش نامعلوم را به زبان ساده بپرسید و شناسه و موضوع را بنویسید. بگویید در غیر آن به کدام مرحله می‌رفت. مقدار را از خود نسازید.
   - **بعداً:** یافته‌های متوسط و کم، و هر یافته‌ای که شدت آن هنوز `pending` است.
2. توسعه‌دهنده را مرحله به مرحله راهنمایی کنید. بگویید مرحلهٔ بعدی چیست و آن مرحله را با شناسه و موضوع هر یافته فهرست کنید. توسعه‌دهنده می‌تواند یک یافته، یک موضوع یا مرحلهٔ فعلی را نام ببرد. نمونهٔ پاسخ: «موضوع قفل ورود را اصلاح کن.» «از عاجل آغاز کن. ادامه بده.» پس از پایان یک مرحله، مرحلهٔ بعدی و موضوع‌های آن را پیشنهاد کنید. سپس توسعه‌دهنده می‌تواند بگوید: «باشه، بله، با بعدی ادامه بده.»
3. تنها پاسخ مستقیم در گفتگو را بپذیرید. «همه را تأیید کن» و «همه را اصلاح کن» کافی نیست؛ یک یافته، یک موضوع یا مرحلهٔ فعلی را بپرسید. اگر پاسخ یک موضوع یا مرحله را نام ببرد، تنها همان یافته‌ها را با شناسه و موضوع تکرار کنید و صبر کنید. آن مجموعه تنها پس از تأیید توسعه‌دهنده، مثلاً با «بله»، تأیید می‌شود. اگر پاسخ روشن نیست، یافته در وضعیت `proposed` می‌ماند. یافتهٔ مرحلهٔ «نیاز به مقدار» تا دادن مقدار نامعلوم و تأیید همان یافته، برای اصلاح تأییدشده نیست.
4. پیش از تطبیق یک اصلاح، هر اثر جانبی را به زبان ساده توضیح دهید: چه چیزی برای کاربران، معلومات، محدودیت‌ها یا قابلیت‌های دیگر تغییر می‌کند. اگر اصلاح اثر جانبی ندارد، همان را بگویید. برای آن اثرات جانبی تأیید بخواهید. تا تأیید اثرات جانبی توسط توسعه‌دهنده، اصلاح را تطبیق نکنید. تأیید مرحله جای این تأیید اثر جانبی را نمی‌گیرد.
5. تصمیم را با نام تأییدکننده، تاریخ، محدوده و عین عبارت در [ثبت تأیید](../templates/approval-record.json) بنویسید. برای تأیید موضوع یا مرحله، `exact_words` درخواست و تأیید توسعه‌دهنده را نگه می‌دارد و `scope` هر شناسهٔ تأییدشده را با موضوع آن، و اثرات جانبی تأییدشده را نام می‌برد. این ثبت تنها یادداشت است و جای پاسخ را نمی‌گیرد.
6. اگر یک اصلاح به یافتهٔ دیگری وابسته است، نخست تأیید هر دو را بگیرید.
7. تنها یافته‌های تأییدشده را اصلاح کنید. پس از پایان آن مرحله توقف کنید، مرحلهٔ بعدی را پیشنهاد کنید و صبر کنید.
8. در گفتگوی جدید، دربارهٔ هر یافتهٔ تأییدشده‌ای که هنوز تطبیق نشده دوباره بپرسید.
9. اگر محدودهٔ اصلاح یا اثرات جانبی آن تغییر کرد، دوباره بپرسید.

**اصلاح اضطراری.** پیش از تکمیل بررسی، تنها برای یافتهٔ عاجل و با تأیید جداگانه مجاز است و `emergency_fix` باید true باشد. تنها کوچک‌ترین تغییری را انجام دهید که خطر را مهار کند. پیش از آن تغییر، اثرات جانبی را توضیح دهید و تأیید آن‌ها را بگیرید. تعویض اعتبارنامه، تغییر محیط اصلی و تماس بیرونی هر کدام تأیید جداگانه می‌خواهد. سپس بررسی را ادامه دهید.

**استثنای حیاتی.** غیرفعال‌کردن محافظت حیاتی به موارد زیر نیاز دارد:

- تأیید توسعه‌دهندهٔ مسئول؛
- تأیید شخص دوم مشخصی که خودش استثنا را درخواست نکرده باشد. CTO اشخاص واجد شرایط را تعیین می‌کند؛ در غیر آن خود CTO تأییدکنندهٔ دوم است. اگر CTO خودش توسعه‌دهندهٔ مسئول باشد، شخص مشخص دیگری لازم است؛
- اطلاع‌دادن هر تأیید، تمدید و انقضا به CTO؛
- دلیل، محدوده، تاریخ انقضا، تاریخ مرور و تدابیر جبرانی.

تأییدکنندهٔ دوم خارج از ایجنت تأیید می‌کند. محل نگهداری آن تأیید را ثبت کنید؛ یک شخص پیش از merge یا نشر آن را بررسی می‌کند. استثنا با یک تأیید معتبر نیست. پس از انقضا وضعیت آن `expired` و کنترول noncompliant می‌شود. هرگز آن را خودکار تمدید نکنید. تأیید مرحله جای شخص دوم را نمی‌گیرد.
