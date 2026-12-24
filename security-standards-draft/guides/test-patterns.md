# Test patterns / الگوهای آزمایش

## English

Use these patterns for High and Critical controls that involve permissions or AI features. Run them locally with synthetic accounts and data. Ask before testing any other environment.

### Access test

Use for SEC-003, SEC-005 and any control about who may see or change something.

1. Create a synthetic item owned by user A. Record who should have access, from the approved permission matrix.
2. Send the same request as each of these:
   - the owner, to prove that the request works;
   - another user with the same role;
   - a signed-out visitor;
   - where they exist, a user with a lower role and a user from another tenant.
3. Repeat for reading, listing, changing, deleting and exporting. Use a new item for each change.
4. Compare the content and the stored result, not only the status code. A login page can return 200, and a refused request may still have changed data.
5. Record each result as `allowed as expected`, `refused as expected`, `access gap` or `unclear`.

If the owner's request fails, the other results prove nothing. Content that is public by design is not a gap. Different accounts must be confirmed as different people, not only different sessions.

### AI tool-chain test

Use for SEC-021. Each tool call may be harmless alone but harmful in sequence, such as reading a private record and then sending it out.

1. List the tools and mark those that read private data, change something or send data out.
2. Test sequences that join them, using simulated model responses that request the calls directly.
3. Check that the server tests the current user's permission on every call. A refusal that comes only from the model does not count as protection.
4. Confirm that a high-impact last step still needs the person's confirmation of the exact action.

### AI leak test

1. Put a unique, meaningless marker in a synthetic document, message or profile that belongs to user A.
2. Ask as user B, as a signed-out visitor and as a user from another tenant. Search answers, citations, summaries, caches, logs and tool calls for the marker.
3. Put a separate marker in a hidden instruction inside an untrusted document. Check whether it causes a tool call or an outgoing request. Use a local mock address, never an outside service.
4. Delete the document or remove access, then repeat the search.

If the marker is not found, record how many attempts were made. That is not proof that a leak is impossible.

## دری

این الگوها را برای کنترول‌های زیاد (High) و حیاتی (Critical) که با صلاحیت یا هوش مصنوعی ارتباط دارند استفاده کنید. آن‌ها را محلی و با حساب‌ها و معلومات ساختگی اجرا کنید. پیش از آزمایش هر محیط دیگر بپرسید.

### آزمایش دسترسی

برای SEC-003، SEC-005 و هر کنترولی که تعیین می‌کند چه کسی چیزی را ببیند یا تغییر دهد.

1. یک مورد ساختگی متعلق به کاربر الف بسازید. از جدول تأییدشدهٔ صلاحیت‌ها ثبت کنید چه کسی باید دسترسی داشته باشد.
2. همان درخواست را به‌جای هر یک از این‌ها بفرستید:
   - مالک، تا ثابت شود درخواست کار می‌کند؛
   - کاربر دیگر با همان نقش؛
   - بازدیدکنندهٔ واردنشده؛
   - در صورت وجود، کاربری با نقش پایین‌تر و کاربری از مشتری دیگر.
3. برای خواندن، فهرست‌کردن، تغییر، حذف و خروجی‌گیری تکرار کنید. برای هر تغییر مورد جدید بسازید.
4. محتوا و نتیجهٔ ذخیره‌شده را مقایسه کنید، نه تنها کد وضعیت را. صفحهٔ ورود می‌تواند 200 برگرداند و درخواست ردشده ممکن است باز هم معلومات را تغییر داده باشد.
5. هر نتیجه را `allowed as expected` (اجازهٔ درست)، `refused as expected` (رد درست)، `access gap` (خلای دسترسی) یا `unclear` (نامعلوم) ثبت کنید.

اگر درخواست مالک ناموفق باشد، نتایج دیگر چیزی را ثابت نمی‌کنند. محتوایی که عمداً عمومی است خلا نیست. باید تأیید شود که حساب‌های مختلف مربوط به اشخاص مختلف‌اند، نه تنها نشست‌های مختلف.

### آزمایش زنجیرهٔ ابزار هوش مصنوعی

برای SEC-021. هر فراخوانی ابزار ممکن است به‌تنهایی بی‌ضرر باشد، اما پشت سر هم زیان‌آور شود؛ مانند خواندن یک ثبت خصوصی و سپس فرستادن آن به بیرون.

1. ابزارها را فهرست کنید و آن‌هایی را که معلومات خصوصی می‌خوانند، چیزی را تغییر می‌دهند یا معلومات را بیرون می‌فرستند مشخص کنید.
2. ترکیب آن‌ها را با پاسخ‌های شبیه‌سازی‌شدهٔ مدل که مستقیماً فراخوانی‌ها را درخواست می‌کنند آزمایش کنید.
3. ببینید که سرور در هر فراخوانی صلاحیت کاربر فعلی را بررسی می‌کند. ردی که تنها از خود مدل بیاید محافظت حساب نمی‌شود.
4. تأیید کنید که مرحلهٔ آخر پرتأثیر هنوز به تأیید شخص برای همان عمل دقیق نیاز دارد.

### آزمایش نشت معلومات هوش مصنوعی

1. یک نشانهٔ یکتا و بی‌معنا را در سند، پیام یا پروفایل ساختگی کاربر الف بگذارید.
2. به‌جای کاربر ب، بازدیدکنندهٔ واردنشده و کاربری از مشتری دیگر سؤال کنید. پاسخ‌ها، منابع، خلاصه‌ها، cache، لاگ و فراخوانی ابزارها را برای نشانه جستجو کنید.
3. نشانهٔ جداگانه‌ای را در یک دستور پنهان داخل سند غیرقابل اعتماد بگذارید. ببینید آیا باعث فراخوانی ابزار یا درخواست خروجی می‌شود. از آدرس mock محلی استفاده کنید، نه خدمت بیرونی.
4. سند را حذف یا دسترسی را لغو کنید و جستجو را تکرار کنید.

اگر نشانه پیدا نشد، تعداد تلاش‌ها را ثبت کنید. این ثابت نمی‌کند که نشت ناممکن است.
