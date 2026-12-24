# Implementing approved fixes / تطبیق اصلاحات تأییدشده

## English

1. Confirm that the audit is complete, or that this is an approved emergency fix.
2. Check the branch and uncommitted changes again. Stop if they conflict with the fix.
3. Change only what the approved findings in the confirmed phase or topic need. Follow the control's implementation requirements. When that phase is done, stop, recommend the next phase with each ID and topic, and wait.
4. Use approved project values. If one is missing, stop and ask.
5. Before changing code, explain the side effects and confirm that the developer approved them. If the side effects were not approved, stop and ask.
6. Ask before adding a dependency, service or paid resource.
7. Report any new weakness as a new finding. Do not fix it.
8. Add or update the required tests, then follow [Testing](security-testing.md).
9. Search the scope again for the same mistake. Report any new instance; do not fix it without approval.
10. Set the finding to `implemented`. It becomes `verified` only after the required tests pass.

Do not commit, push, merge or deploy.

## دری

1. مطمئن شوید که بررسی کامل است، یا این کار اصلاح اضطراری تأییدشده است.
2. برنچ و تغییرات ثبت‌نشده را دوباره ببینید. اگر با اصلاح تداخل دارند، توقف کنید.
3. تنها آنچه را که یافته‌های تأییدشدهٔ مرحله یا موضوع تأییدشده نیاز دارند تغییر دهید. شرایط تطبیق همان کنترول را رعایت کنید. پس از پایان آن مرحله توقف کنید، مرحلهٔ بعدی را با شناسه و موضوع هر یافته پیشنهاد کنید و صبر کنید.
4. از مقدارهای تأییدشدهٔ پروژه استفاده کنید. اگر مقداری موجود نیست، توقف کنید و بپرسید.
5. پیش از تغییر کد، اثرات جانبی را توضیح دهید و مطمئن شوید توسعه‌دهنده آن‌ها را تأیید کرده است. اگر اثرات جانبی تأیید نشده، توقف کنید و بپرسید.
6. پیش از افزودن وابستگی، خدمت یا منبع پولی بپرسید.
7. هر ضعف جدید را به‌عنوان یافتهٔ جدید گزارش دهید. آن را اصلاح نکنید.
8. آزمایش‌های لازم را اضافه یا به‌روز کنید و سپس [روند آزمایش](security-testing.md) را دنبال کنید.
9. همان اشتباه را دوباره در محدوده جستجو کنید. مورد جدید را گزارش دهید و بدون تأیید اصلاح نکنید.
10. وضعیت یافته را `implemented` بگذارید. تنها پس از موفقیت آزمایش‌های لازم `verified` می‌شود.

کامیت، push، merge یا نشر نکنید.
