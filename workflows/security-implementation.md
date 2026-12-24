# Implementing approved fixes / تطبیق اصلاحات تأییدشده

## English

1. Confirm that the audit is complete, or that this is an approved emergency fix.
2. Check the branch and uncommitted changes again. Stop if they conflict with the fix.
3. Change only what the approved findings in the confirmed group need. Follow the control's implementation requirements. When that group is done, stop and ask before the next group.
4. Use approved project values. If one is missing, stop and ask.
5. Ask before adding a dependency, service or paid resource.
6. Report any new weakness as a new finding. Do not fix it.
7. Add or update the required tests, then follow [Testing](security-testing.md).
8. Search the scope again for the same mistake. Report any new instance; do not fix it without approval.
9. Set the finding to `implemented`. It becomes `verified` only after the required tests pass.

Do not commit, push, merge or deploy.

## دری

1. مطمئن شوید که بررسی کامل است، یا این کار اصلاح اضطراری تأییدشده است.
2. برنچ و تغییرات ثبت‌نشده را دوباره ببینید. اگر با اصلاح تداخل دارند، توقف کنید.
3. تنها آنچه را که یافته‌های تأییدشدهٔ گروه تأییدشده نیاز دارند تغییر دهید. شرایط تطبیق همان کنترول را رعایت کنید. پس از پایان آن گروه توقف کنید و پیش از گروه بعدی بپرسید.
4. از مقدارهای تأییدشدهٔ پروژه استفاده کنید. اگر مقداری موجود نیست، توقف کنید و بپرسید.
5. پیش از افزودن وابستگی، خدمت یا منبع پولی بپرسید.
6. هر ضعف جدید را به‌عنوان یافتهٔ جدید گزارش دهید. آن را اصلاح نکنید.
7. آزمایش‌های لازم را اضافه یا به‌روز کنید و سپس [روند آزمایش](security-testing.md) را دنبال کنید.
8. همان اشتباه را دوباره در محدوده جستجو کنید. مورد جدید را گزارش دهید و بدون تأیید اصلاح نکنید.
9. وضعیت یافته را `implemented` بگذارید. تنها پس از موفقیت آزمایش‌های لازم `verified` می‌شود.

کامیت، push، merge یا نشر نکنید.
