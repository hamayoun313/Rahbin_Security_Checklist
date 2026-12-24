# SEC-015 — GitHub & CI/CD Security / امنیت GitHub و CI/CD

**Version / نسخه:** 0.9.6-draft · **Status / وضعیت:** approved, baselines approved / تأییدشده، سطوح پایه تأییدشده

## Overview / معرفی

### English

**Purpose.** Make sure only reviewed code from approved people can use the pipeline, its secrets and the release process.

**Applies to** any project with a shared code repository, automated build, test, release or deployment. GitHub is the company's usual service, but the same rules apply to other platforms. Mark a control `not_applicable`, with evidence, when the project has no such function.

**Rules for every control**

- An agent works only on the local copy. It must not sign in to GitHub, use stored credentials, or push, merge, publish, deploy or change repository settings.
- Read workflow files locally. For settings that exist only online, ask the developer for evidence without secrets, or record `unable_to_verify`.
- Keep the project's own branch process, such as working on `develop` and merging to `main` for a release.
- Secret rules belong to [SEC-009](SEC-009-secrets.md), packages to [SEC-014](SEC-014-dependencies.md) and deployment approval to [Production deployment](../workflows/production-deployment.md).

**Exceptions.** Turning off a protection whose baseline is Critical needs the [two-person exception](../workflows/finding-approval.md).

**Reporting.** Follow [Security audit](../workflows/security-audit.md) and [Severity scoring](../guides/severity-scoring.md). Sources are in the [source map](../references/source-map.md).

### دری

**هدف.** تنها کد مرورشده از اشخاص تأییدشده بتواند از pipeline، اسرار آن و روند نشر استفاده کند.

**کاربرد** برای هر پروژه‌ای که مخزن مشترک کد، build، آزمایش، نشر یا استقرار خودکار دارد. GitHub خدمت معمول شرکت است، اما همین قوانین برای پلتفرم دیگر هم کاربرد دارد. اگر پروژه چنین وظیفه‌ای ندارد، کنترول را با شواهد `not_applicable` ثبت کنید.

**قوانین برای همهٔ کنترول‌ها**

- ایجنت تنها روی کاپی محلی کار می‌کند. نباید وارد GitHub شود، اعتبارنامهٔ ذخیره‌شده را استفاده کند، یا push، merge، نشر، استقرار و تغییر تنظیمات مخزن انجام دهد.
- فایل workflow را محلی بخوانید. برای تنظیماتی که تنها آنلاین است، از توسعه‌دهنده شواهد بدون راز بخواهید یا `unable_to_verify` ثبت کنید.
- روند برنچ خود پروژه را حفظ کنید، مانند کار در `develop` و merge به `main` برای نشر.
- قوانین راز مربوط به [SEC-009](SEC-009-secrets.md)، بسته مربوط به [SEC-014](SEC-014-dependencies.md) و تأیید استقرار مربوط به [نشر در محیط اصلی](../workflows/production-deployment.md) است.

**استثناها.** غیرفعال‌کردن محافظتی که سطح پایهٔ آن Critical است به [استثنای دو نفره](../workflows/finding-approval.md) نیاز دارد.

**گزارش.** [بررسی امنیتی](../workflows/security-audit.md) و [نمره‌دهی شدت خطر](../guides/severity-scoring.md) را رعایت کنید. منابع در [نقشهٔ منابع](../references/source-map.md) هستند.

## Controls / کنترول‌ها

### SEC-015-001 — Repository access and administration / دسترسی و مدیریت مخزن

**Baseline / سطح پایه:** High (approved / تأییدشده) — a repository administrator can remove other protections. / مدیر مخزن می‌تواند محافظت‌های دیگر را حذف کند.

#### English

- **Requirement:** Repository access must be personal, protected with MFA and limited to the person's work. Administrator access must be given only to approved people and reviewed regularly.
- **Applies when:** The project has a shared repository.
- **Audit:** Ask for a member, team, app, key and role list without secret values. Look for people who left, shared accounts, wide app permissions, unused deployment keys and too many administrators. Confirm that private repositories are meant to be private.
- **Project settings:** Approved roles and administrators, outside member rules, review interval, recovery owner, and allowed apps.
- **Implementation:** Give access through teams with the lowest suitable role. Require MFA for every member. Keep at least the approved number of administrators for recovery, but no more than needed. Give apps and automation only the selected repositories and permissions. Set end dates for outside access. Remove access on the day a person leaves. A person makes these online changes.
- **Tests:**
  - `P1` Supplied evidence shows each member's approved role and MFA requirement.
  - `N1` A made-up access list with a former member, shared account or unapproved administrator fails the check.
  - `N2` An app or key with an unapproved repository or permission fails the check.
  - `N3` A member without administrator rights cannot change protection settings in an approved test repository.

#### دری

- **نیازمندی:** دسترسی مخزن باید شخصی، محافظت‌شده با MFA و محدود به کار شخص باشد. دسترسی مدیر باید تنها به شخص تأییدشده داده و به‌طور منظم مرور شود.
- **زمان کاربرد:** زمانی که پروژه مخزن مشترک دارد.
- **بررسی:** فهرست عضو، تیم، برنامه، کلید و نقش را بدون مقدار راز بخواهید. شخص رفته، حساب مشترک، صلاحیت وسیع برنامه، کلید استقرار بی‌استفاده و مدیران زیاد را جستجو کنید. تأیید کنید که مخزن خصوصی باید خصوصی باشد.
- **تنظیمات پروژه:** نقش‌ها و مدیران تأییدشده، قانون عضو بیرونی، فاصلهٔ مرور، مسئول بازیابی، و برنامه‌های مجاز.
- **تطبیق:** از طریق تیم با پایین‌ترین نقش مناسب دسترسی بدهید. برای هر عضو MFA بخواهید. حداقل تعداد تأییدشدهٔ مدیر برای بازیابی را نگه دارید، اما بیشتر از نیاز نه. به برنامه و سیستم خودکار تنها مخزن و صلاحیت انتخاب‌شده بدهید. برای دسترسی بیرونی تاریخ پایان بگذارید. در روز خروج شخص دسترسی را بگیرید. تغییر آنلاین را یک شخص انجام می‌دهد.
- **آزمایش‌ها:**
  - `P1` شواهد داده‌شده نقش تأییدشده و الزام MFA هر عضو را نشان می‌دهد.
  - `N1` فهرست ساختگی دارای عضو سابق، حساب مشترک یا مدیر تأییدنشده در بررسی ناکام می‌شود.
  - `N2` برنامه یا کلید با مخزن یا صلاحیت تأییدنشده در بررسی ناکام می‌شود.
  - `N3` عضو بدون صلاحیت مدیر تنظیمات محافظت را در مخزن آزمایشی تأییدشده تغییر داده نمی‌تواند.

### SEC-015-002 — Protected branches and review / محافظت برنچ و مرور

**Baseline / سطح پایه:** High (approved / تأییدشده) — one unreviewed change can reach customers. / یک تغییر مرورنشده می‌تواند به مشتریان برسد.

#### English

- **Requirement:** Protected branches must accept only reviewed changes that pass the required checks. Direct pushes, forced changes and deletion must be blocked except through an approved emergency process.
- **Applies when:** The project has a branch used for release, deployment or shared work.
- **Audit:** Ask for evidence of protection on `main`, release branches and any other branch the project protects. Check who can bypass it, whether new commits cancel an old approval and whether version tags are protected.
- **Project settings:** Protected branches and tags, number and type of reviewers, required checks, emergency process, and the rule for a team with one developer.
- **Implementation:** Require at least one person other than the author where the team allows it. Ask for a new review after a change. Require named security reviewers for sensitive files. Require checks from the approved workflow, not only a check with the same name. Record each bypass and review it afterwards. An AI review does not count as the person's approval. If only one developer exists, record the approved alternative.
- **Tests:**
  - `P1` A reviewed change with passing checks can be merged in an approved test repository.
  - `N1` A direct push, forced change or branch deletion is refused.
  - `N2` Missing review, failed check or approval before the latest commit blocks merging.
  - `N3` The author or an AI agent cannot provide the required independent approval.

#### دری

- **نیازمندی:** برنچ محافظت‌شده باید تنها تغییر مرورشده با آزمایش موفق را بپذیرد. push مستقیم، تغییر اجباری و حذف باید به‌جز روند اضطراری تأییدشده مسدود باشد.
- **زمان کاربرد:** زمانی که پروژه برنچ نشر، استقرار یا کار مشترک دارد.
- **بررسی:** شواهد محافظت `main`، برنچ نشر و هر برنچ محافظت‌شدهٔ پروژه را بخواهید. ببینید چه کسی از آن گذشته می‌تواند، commit جدید تأیید قبلی را باطل می‌کند یا نه، و tag نسخه محافظت شده است یا نه.
- **تنظیمات پروژه:** برنچ و tag محافظت‌شده، تعداد و نوع مرورکننده، آزمایش لازم، روند اضطراری، و قانون تیم یک‌نفره.
- **تطبیق:** اگر تیم امکان دارد حداقل یک شخص غیر از نویسنده را الزامی کنید. پس از تغییر، مرور جدید بخواهید. برای فایل حساس مرورکنندهٔ امنیتی مشخص بخواهید. نتیجه را از workflow تأییدشده بخواهید، نه تنها بررسی با همان نام. هر عبور از محافظت را ثبت و بعداً مرور کنید. مرور هوش مصنوعی تأیید شخص حساب نمی‌شود. اگر تنها یک توسعه‌دهنده وجود دارد، بدیل تأییدشده را ثبت کنید.
- **آزمایش‌ها:**
  - `P1` تغییر مرورشده با آزمایش موفق در مخزن آزمایشی تأییدشده merge می‌شود.
  - `N1` push مستقیم، تغییر اجباری یا حذف برنچ رد می‌شود.
  - `N2` نبود مرور، آزمایش ناکام یا تأیید پیش از آخرین commit مانع merge می‌شود.
  - `N3` نویسنده یا ایجنت هوش مصنوعی تأیید مستقل لازم را داده نمی‌تواند.

### SEC-015-003 — Review of workflow changes / مرور تغییرات workflow

**Baseline / سطح پایه:** High (approved / تأییدشده) — a small workflow change can gain secrets or skip checks. / تغییر کوچک workflow می‌تواند به راز برسد یا بررسی را حذف کند.

#### English

- **Requirement:** Changes to workflows, build scripts, release settings and protection files must be reviewed by a named person who understands their access.
- **Applies when:** The project has automated workflows.
- **Audit:** List workflow files and every script or shared workflow they call. Compare recent changes with reviews. Look for new permissions, triggers, secrets, outside actions, removed checks and commands built from titles, branch names or messages.
- **Project settings:** Sensitive files, named reviewers, approved triggers, and rules for shared workflows.
- **Implementation:** Mark sensitive files so that their owner must review them. Treat titles, branch names, comments and messages as untrusted data; pass them as values and never join them into a command. Check the workflow format and permissions automatically. Explain the security effect in the change request. Protect shared workflows in the same way.
- **Tests:**
  - `P1` A reviewed workflow passes the format and permission checks.
  - `N1` A sensitive test change without its named reviewer cannot be merged.
  - `N2` A harmless marker in a branch name or title does not run as a command.
  - `N3` A workflow with a new unapproved trigger or permission, or a missing required check, fails.

#### دری

- **نیازمندی:** تغییر workflow، اسکریپت build، تنظیمات نشر و فایل محافظت باید توسط شخص مشخص که دسترسی آن را می‌فهمد مرور شود.
- **زمان کاربرد:** زمانی که پروژه workflow خودکار دارد.
- **بررسی:** فایل workflow و هر اسکریپت یا workflow مشترک فراخوانده‌شده را فهرست کنید. تغییرات اخیر را با مرورها مقایسه کنید. اجازه، trigger، راز یا action بیرونی جدید، بررسی حذف‌شده و دستور ساخته‌شده از عنوان، نام برنچ یا پیام را جستجو کنید.
- **تنظیمات پروژه:** فایل حساس، مرورکنندهٔ مشخص، trigger تأییدشده، و قانون workflow مشترک.
- **تطبیق:** فایل حساس را طوری مشخص کنید که مرور مالک الزامی باشد. عنوان، نام برنچ، نظر و پیام را غیرقابل اعتماد بشمارید؛ آن را به‌صورت مقدار بدهید و هرگز در دستور وصل نکنید. شکل و صلاحیت workflow را خودکار بررسی کنید. اثر امنیتی را در درخواست تغییر توضیح دهید. workflow مشترک را هم به همین شکل محافظت کنید.
- **آزمایش‌ها:**
  - `P1` workflow مرورشده در بررسی شکل و صلاحیت موفق می‌شود.
  - `N1` تغییر آزمایشی حساس بدون مرورکنندهٔ مشخص merge نمی‌شود.
  - `N2` نشانهٔ بی‌ضرر در نام برنچ یا عنوان به‌صورت دستور اجرا نمی‌شود.
  - `N3` workflow دارای trigger یا اجازهٔ تأییدنشدهٔ جدید یا بدون بررسی لازم ناکام می‌شود.

### SEC-015-004 — Pipeline secrets and token scope / اسرار pipeline و محدودهٔ توکن

**Baseline / سطح پایه:** Critical (approved / تأییدشده) — these credentials can often change production. / این اعتبارنامه‌ها اغلب می‌توانند محیط اصلی را تغییر دهند.

#### English

- **Requirement:** Each pipeline job must receive only the secrets and permissions it needs, for the shortest possible time. Production credentials must be available only to an approved release job.
- **Applies when:** A pipeline uses a token, secret, cloud identity or signing key.
- **Audit:** Map each job to its secret names, token permissions and environment, without values. Look for default write access, secrets shared with every job, permanent cloud keys and jobs that can choose production.
- **Project settings:** Permissions for each job, approved environments, credential lifetime, and owner.
- **Implementation:** Start with read-only or no access, and add named permissions to one job. Prefer short-lived cloud identity tied to the exact repository, branch and environment. Keep production secrets behind the release approval. Do not pass secrets to a whole workflow or save them in files, caches or outputs. Replace long-lived credentials as SEC-009-008 states.
- **Tests:**
  - `P1` The approved test release job gets its test credential and completes its work.
  - `N1` A build or test job cannot use the release credential.
  - `N2` A credential request from another repository, branch or environment is refused by the policy test.
  - `N3` A workflow with missing or wide token permissions fails the check.
  - `N4` A made-up secret is missing from output, cache and artifacts.

#### دری

- **نیازمندی:** هر کار pipeline باید تنها راز و صلاحیت لازم را برای کوتاه‌ترین زمان ممکن دریافت کند. اعتبارنامهٔ محیط اصلی باید تنها برای کار نشر تأییدشده قابل دسترس باشد.
- **زمان کاربرد:** زمانی که pipeline توکن، راز، هویت ابری یا کلید امضا دارد.
- **بررسی:** هر کار را بدون مقدار، به نام راز، صلاحیت توکن و محیط آن وصل کنید. صلاحیت نوشتن پیش‌فرض، راز مشترک برای همهٔ کارها، کلید دایمی ابری و کاری را که محیط اصلی را انتخاب کرده می‌تواند جستجو کنید.
- **تنظیمات پروژه:** صلاحیت هر کار، محیط تأییدشده، عمر اعتبارنامه، و مالک.
- **تطبیق:** از تنها‌خواندنی یا بدون دسترسی آغاز و صلاحیت مشخص را به یک کار بیفزایید. هویت کوتاه‌مدت ابری وصل به مخزن، برنچ و محیط دقیق را ترجیح دهید. راز محیط اصلی را پشت تأیید نشر نگه دارید. راز را به تمام workflow ندهید و در فایل، cache یا خروجی ذخیره نکنید. اعتبارنامهٔ طولانی‌مدت را مطابق SEC-009-008 تعویض کنید.
- **آزمایش‌ها:**
  - `P1` کار نشر آزمایشی تأییدشده اعتبارنامهٔ آزمایشی را می‌گیرد و کار را تکمیل می‌کند.
  - `N1` کار build یا آزمایش از اعتبارنامهٔ نشر استفاده کرده نمی‌تواند.
  - `N2` درخواست اعتبارنامه از مخزن، برنچ یا محیط دیگر در آزمایش پالیسی رد می‌شود.
  - `N3` workflow با صلاحیت توکن نامشخص یا وسیع در بررسی ناکام می‌شود.
  - `N4` راز ساختگی در خروجی، cache و محصول build نیست.

### SEC-015-005 — Untrusted code in pipelines / کد غیرقابل اعتماد در pipeline

**Baseline / سطح پایه:** Critical (approved / تأییدشده) — outside code could steal release credentials. / کد بیرونی می‌تواند اعتبارنامهٔ نشر را بدزدد.

#### English

- **Requirement:** Code from an outside contributor, unapproved branch or unreviewed change must never run with secrets, write access or access to a trusted runner.
- **Applies when:** The pipeline can run code from a change request, fork, outside contribution or unprotected branch.
- **Audit:** Find every trigger and follow what code it downloads and runs. Look for trusted workflows that open code from the change request, shared caches, artifacts from an untrusted job and commands started by a comment. Building or installing the code counts as running it.
- **Project settings:** Who counts as trusted, approval needed before a run, permitted checks, and separation method.
- **Implementation:** Run untrusted code only in a new isolated runner with read-only access and no secret. Do not check out untrusted code in a workflow that has higher rights. Separate caches and artifacts. Treat files from an untrusted job as data and check them before use. Approve the exact commit; a later commit needs a new approval.
- **Tests:**
  - `P1` A safe test contribution runs its normal checks without secrets.
  - `N1` Its code cannot read a made-up secret or gain write access.
  - `N2` It cannot change a cache or artifact used by a trusted job.
  - `N3` A new commit does not use the earlier approval.
  - `N4` A workflow that combines untrusted code with a secret or write access fails the check.

#### دری

- **نیازمندی:** کد همکار بیرونی، برنچ تأییدنشده یا تغییر مرورنشده هرگز نباید با راز، صلاحیت نوشتن یا دسترسی به runner قابل اعتماد اجرا شود.
- **زمان کاربرد:** زمانی که pipeline کد درخواست تغییر، fork، همکاری بیرونی یا برنچ محافظت‌نشده را اجرا کرده می‌تواند.
- **بررسی:** هر trigger را پیدا و کد دانلود و اجراشدهٔ آن را دنبال کنید. workflow قابل اعتمادی که کد درخواست تغییر را باز می‌کند، cache مشترک، محصول کار غیرقابل اعتماد و دستور آغازشده با نظر را جستجو کنید. build یا نصب کد هم اجرای آن است.
- **تنظیمات پروژه:** تعریف شخص قابل اعتماد، تأیید لازم پیش از اجرا، بررسی مجاز، و روش جداسازی.
- **تطبیق:** کد غیرقابل اعتماد را تنها در runner تازه و جدا با دسترسی خواندن و بدون راز اجرا کنید. آن را در workflow دارای صلاحیت بالاتر checkout نکنید. cache و محصول را جدا کنید. فایل کار غیرقابل اعتماد را معلومات بشمارید و پیش از استفاده بررسی کنید. commit دقیق را تأیید کنید؛ commit بعدی تأیید جدید می‌خواهد.
- **آزمایش‌ها:**
  - `P1` همکاری آزمایشی مصون بررسی عادی را بدون راز اجرا می‌کند.
  - `N1` کد آن راز ساختگی را خوانده یا صلاحیت نوشتن گرفته نمی‌تواند.
  - `N2` cache یا محصول مورد استفادهٔ کار قابل اعتماد را تغییر داده نمی‌تواند.
  - `N3` commit جدید از تأیید قبلی استفاده نمی‌کند.
  - `N4` workflow دارای کد غیرقابل اعتماد همراه راز یا صلاحیت نوشتن در بررسی ناکام می‌شود.

### SEC-015-006 — Pinned and verified CI dependencies / وابستگی‌های ثابت و تأییدشدهٔ CI

**Baseline / سطح پایه:** High (approved / تأییدشده) — an outside pipeline action can change without a project change. / action بیرونی می‌تواند بدون تغییر پروژه عوض شود.

#### English

- **Requirement:** Outside actions, workflows, images and tools used by the pipeline must be approved and fixed to an exact reviewed version that cannot move.
- **Applies when:** The pipeline uses anything from outside the repository.
- **Audit:** List each action, image and downloaded tool, including those called by another action. Look for branch names, movable tags, "latest" and downloads without a hash. Check the publisher and permissions.
- **Project settings:** Approved publishers, exact version rule, update owner, and review evidence.
- **Implementation:** Use a full commit identifier for actions and a content identifier for images. Keep a readable version note beside it. Follow SEC-014-002 and SEC-014-003 for tools. Review the actual change before updating. Prefer a small reviewed script when an outside action is unnecessary. Remove unused actions.
- **Tests:**
  - `P1` An approved exact version passes the check.
  - `N1` A branch, movable tag, short identifier or "latest" fails.
  - `N2` A changed test tool or image does not pass its integrity check.
  - `N3` An unapproved publisher or indirect action is reported.

#### دری

- **نیازمندی:** action، workflow، تصویر و ابزار بیرونی pipeline باید تأیید و به نسخهٔ دقیق مرورشده و غیرقابل حرکت ثابت شود.
- **زمان کاربرد:** زمانی که pipeline چیزی بیرون از مخزن استفاده می‌کند.
- **بررسی:** هر action، تصویر و ابزار دانلودشده را فهرست کنید، به‌شمول مورد فراخواندهٔ action دیگر. نام برنچ، tag متحرک، «latest» و دانلود بدون هش را جستجو کنید. ناشر و صلاحیت را ببینید.
- **تنظیمات پروژه:** ناشر تأییدشده، قانون نسخهٔ دقیق، مسئول به‌روزرسانی، و شواهد مرور.
- **تطبیق:** برای action شناسهٔ کامل commit و برای تصویر شناسهٔ محتوا را استفاده کنید. یادداشت خوانای نسخه را در کنار آن بگذارید. برای ابزار SEC-014-002 و SEC-014-003 را رعایت کنید. پیش از به‌روزرسانی تغییر واقعی را مرور کنید. اگر action بیرونی غیرضروری است، اسکریپت کوچک مرورشده را ترجیح دهید. action بی‌استفاده را حذف کنید.
- **آزمایش‌ها:**
  - `P1` نسخهٔ دقیق تأییدشده در بررسی موفق می‌شود.
  - `N1` برنچ، tag متحرک، شناسهٔ کوتاه یا «latest» ناکام می‌شود.
  - `N2` ابزار یا تصویر آزمایشی تغییریافته از بررسی integrity نمی‌گذرد.
  - `N3` ناشر تأییدنشده یا action غیرمستقیم گزارش می‌شود.

### SEC-015-007 — Build artifact integrity / درستی محصول build

**Baseline / سطح پایه:** High (approved / تأییدشده) — the released file could differ from the reviewed code. / فایل نشرشده می‌تواند با کد مرورشده متفاوت باشد.

#### English

- **Requirement:** The project must be able to prove which commit, workflow and build created each release. The exact tested file must be the one that is released.
- **Applies when:** The project builds a package, app, image or other release file.
- **Audit:** Follow a file from build to release. Look for building again after tests, files uploaded by hand, names that can be replaced and a deployment that does not check the hash. Compare the record with the approved commit.
- **Project settings:** Release files, proof or signature method, storage, and who can publish.
- **Implementation:** Build once in the approved pipeline from the protected commit. Record the commit, workflow, inputs and hash. Sign the file or create verified build evidence where supported. Move the same file through testing and release. Before release, check both its hash and expected source. Store releases where they cannot be replaced.
- **Tests:**
  - `P1` An unchanged test file matches its recorded commit, build and hash.
  - `N1` A file with one changed byte is refused.
  - `N2` A valid file from another repository, branch or workflow is refused.
  - `N3` An existing release file cannot be silently replaced.

#### دری

- **نیازمندی:** پروژه باید ثابت کرده بتواند که کدام commit، workflow و build هر نسخه را ساخته است. فایل آزمایش‌شده باید دقیقاً همان فایل نشر باشد.
- **زمان کاربرد:** زمانی که پروژه بسته، برنامه، تصویر یا فایل نشر دیگر می‌سازد.
- **بررسی:** فایل را از build تا نشر دنبال کنید. build دوباره پس از آزمایش، بارگذاری دستی، نام قابل جایگزینی و استقرار بدون بررسی هش را جستجو کنید. ثبت را با commit تأییدشده مقایسه کنید.
- **تنظیمات پروژه:** فایل نشر، روش ثبوت یا امضا، محل ذخیره، و شخص مجاز برای نشر.
- **تطبیق:** یک بار در pipeline تأییدشده و از commit محافظت‌شده build کنید. commit، workflow، ورودی‌ها و هش را ثبت کنید. در صورت امکان فایل را امضا یا شواهد تأییدشدهٔ build بسازید. همان فایل را از آزمایش تا نشر انتقال دهید. پیش از نشر هش و منبع مورد انتظار را بررسی کنید. نسخه را در محل غیرقابل جایگزینی ذخیره کنید.
- **آزمایش‌ها:**
  - `P1` فایل آزمایشی بدون تغییر با commit، build و هش ثبت‌شده مطابقت دارد.
  - `N1` فایل با یک بایت تغییر رد می‌شود.
  - `N2` فایل معتبر مخزن، برنچ یا workflow دیگر رد می‌شود.
  - `N3` فایل نسخهٔ موجود بی‌خبر جایگزین نمی‌شود.

### SEC-015-008 — Release and deployment gates / دروازه‌های نشر و استقرار

**Baseline / سطح پایه:** High (approved / تأییدشده) — a release can affect every customer at once. / نشر می‌تواند هم‌زمان بر همهٔ مشتریان اثر کند.

#### English

- **Requirement:** Production deployment must require the exact release, passing required checks and separate approval from the responsible project developer. Approval of code or a fix is not deployment approval.
- **Applies when:** The project releases or deploys to production.
- **Audit:** Compare the pipeline with the production deployment workflow. Look for automatic production deployment, approval that does not name a release, skipped checks and people who can bypass the gate. Never start a deployment to test it.
- **Project settings:** Approver, required checks, allowed time, emergency process, rollback steps, and who runs the deployment.
- **Implementation:** Follow Production deployment for the approval record. Tie approval to the commit, file hash and environment. Cancel it when any of them changes. Stop on a missing or failed check, and show active critical exceptions. Allow one production deployment at a time. Practice rollback in a test environment. A person or approved automation deploys, not the agent.
- **Tests:**
  - `P1` An approved test release passes the gate and uses the exact approved file.
  - `N1` Missing approval or a failed, skipped or missing check stops it.
  - `N2` Approval for another release, hash or environment is refused.
  - `N3` A merge or approved fix alone does not deploy to production.
  - `N4` Two deployments at once cannot both change the test environment.

#### دری

- **نیازمندی:** استقرار محیط اصلی باید نسخهٔ دقیق، موفقیت بررسی‌های لازم و تأیید جداگانهٔ توسعه‌دهندهٔ مسئول را بخواهد. تأیید کد یا اصلاح، تأیید استقرار نیست.
- **زمان کاربرد:** زمانی که پروژه در محیط اصلی نشر یا مستقر می‌شود.
- **بررسی:** pipeline را با روند نشر محیط اصلی مقایسه کنید. استقرار خودکار، تأیید بدون نام نسخه، بررسی حذف‌شده و شخص دارای توان عبور از دروازه را جستجو کنید. هرگز برای آزمایش استقرار را آغاز نکنید.
- **تنظیمات پروژه:** تأییدکننده، بررسی لازم، زمان مجاز، روند اضطراری، مراحل بازگشت، و شخص اجراکننده.
- **تطبیق:** برای ثبت تأیید، روند نشر در محیط اصلی را رعایت کنید. تأیید را به commit، هش فایل و محیط وصل و با تغییر هر کدام باطل کنید. در نبود یا ناکامی بررسی متوقف شوید و استثنای حیاتی فعال را نشان دهید. در یک زمان تنها یک استقرار محیط اصلی را اجازه دهید. بازگشت را در محیط آزمایشی تمرین کنید. شخص یا سیستم خودکار تأییدشده مستقر می‌کند، نه ایجنت.
- **آزمایش‌ها:**
  - `P1` نسخهٔ آزمایشی تأییدشده از دروازه می‌گذرد و دقیقاً همان فایل تأییدشده را استفاده می‌کند.
  - `N1` نبود تأیید یا بررسی ناکام، حذف‌شده یا ناموجود آن را متوقف می‌کند.
  - `N2` تأیید نسخه، هش یا محیط دیگر رد می‌شود.
  - `N3` merge یا اصلاح تأییدشده به‌تنهایی در محیط اصلی مستقر نمی‌شود.
  - `N4` دو استقرار هم‌زمان هر دو محیط آزمایشی را تغییر داده نمی‌توانند.

### SEC-015-009 — Runner isolation / جداسازی runner

**Baseline / سطح پایه:** High (approved / تأییدشده) — a used runner may keep files or secrets for the next job. / runner استفاده‌شده می‌تواند فایل یا راز را برای کار بعدی نگه دارد.

#### English

- **Requirement:** Jobs with different trust or secrets must not share a runner's files, memory, network access or saved credentials. A release job must use a clean, protected runner.
- **Applies when:** The project runs pipeline jobs.
- **Audit:** Check runner type, who can use it, how it is cleaned, its network and its permissions. Look for permanent runners used by many repositories, container control access and production network access from test jobs.
- **Project settings:** Trusted jobs, runner groups, cleaning or replacement method, network rules, and update owner.
- **Implementation:** Prefer a new runner for each job. Put release runners in a separate group limited to the approved repository and workflow. Give the service a low-permission account and limit outgoing connections. Destroy the runner after sensitive work; deleting its work folder alone may not be enough. Patch the image as SEC-013-006 states.
- **Tests:**
  - `P1` Two ordinary test jobs complete in clean environments.
  - `N1` The second job cannot find a file, process or made-up credential left by the first.
  - `N2` An unapproved repository or workflow cannot use the release runner.
  - `N3` A test runner cannot reach a local mock of the production network.

#### دری

- **نیازمندی:** کارهای دارای اعتماد یا راز متفاوت نباید فایل، حافظه، شبکه یا اعتبارنامهٔ runner را شریک کنند. کار نشر باید runner پاک و محافظت‌شده داشته باشد.
- **زمان کاربرد:** زمانی که پروژه کار pipeline اجرا می‌کند.
- **بررسی:** نوع runner، استفاده‌کننده، روش پاک‌سازی، شبکه و صلاحیت آن را ببینید. runner دایمی مشترک میان مخازن، دسترسی کنترول container و دسترسی کار آزمایشی به شبکهٔ محیط اصلی را جستجو کنید.
- **تنظیمات پروژه:** کار قابل اعتماد، گروه runner، روش پاک‌سازی یا تعویض، قانون شبکه، و مسئول به‌روزرسانی.
- **تطبیق:** برای هر کار runner تازه را ترجیح دهید. runner نشر را در گروه جدا و محدود به مخزن و workflow تأییدشده بگذارید. به خدمت حساب کم‌صلاحیت بدهید و اتصال خروجی را محدود کنید. پس از کار حساس runner را نابود کنید؛ حذف پوشهٔ کار به‌تنهایی شاید کافی نباشد. تصویر را مطابق SEC-013-006 به‌روز کنید.
- **آزمایش‌ها:**
  - `P1` دو کار آزمایشی عادی در محیط پاک تکمیل می‌شوند.
  - `N1` کار دوم فایل، process یا اعتبارنامهٔ ساختگی کار اول را پیدا نمی‌کند.
  - `N2` مخزن یا workflow تأییدنشده از runner نشر استفاده کرده نمی‌تواند.
  - `N3` runner آزمایشی به mock محلی شبکهٔ محیط اصلی نمی‌رسد.

### SEC-015-010 — Pipeline logs and artifact retention / لاگ pipeline و نگهداری محصول

**Baseline / سطح پایه:** Medium (approved / تأییدشده) — records help an investigation but can also hold private data. / ثبت‌ها به تحقیق کمک می‌کنند، اما می‌توانند معلومات خصوصی داشته باشند.

#### English

- **Requirement:** The project must keep useful pipeline and release records for the approved time, limit who can read them and remove secrets and private data.
- **Applies when:** The project has a pipeline or shared build files.
- **Audit:** Check supplied samples for user, commit, action, result and approval. Look for full environment output, customer data, public artifacts and records deleted too soon. Search with a made-up secret.
- **Project settings:** Events and artifacts kept, retention, readers, deletion, and rule for security investigations. General log rules are in [SEC-016](SEC-016-logging-alerts.md).

#### دری

- **نیازمندی:** پروژه باید ثبت مفید pipeline و نشر را برای مدت تأییدشده نگه دارد، خوانندگان را محدود و راز و معلومات خصوصی را حذف کند.
- **زمان کاربرد:** زمانی که پروژه pipeline یا فایل build مشترک دارد.
- **بررسی:** نمونهٔ داده‌شده را برای کاربر، commit، عمل، نتیجه و تأیید ببینید. خروجی کامل متغیر محیطی، معلومات مشتری، محصول عمومی و ثبت زود حذف‌شده را جستجو کنید. با راز ساختگی جستجو کنید.
- **تنظیمات پروژه:** رویداد و محصول قابل نگهداری، مدت، خوانندگان، حذف، و قانون تحقیق امنیتی. قوانین عمومی لاگ در [SEC-016](SEC-016-logging-alerts.md) است.
