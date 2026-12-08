# ProjectManagement — قالب مدیریت پروژه و مهندسی نرم‌افزار

**ProjectManagement** یک قالب آماده و قابل‌سفارشی‌سازی برای **مدیریت پروژه، برنامه‌ریزی و تحویل نرم‌افزار، مهندسی نرم‌افزار، تضمین کیفیت و توسعه با کمک هوش مصنوعی** است.

اگر می‌خواهید پروژه نرم‌افزاری خود را منظم شروع کنید، وظایف و مسئولیت‌ها را روشن نگه دارید، تصمیم‌ها را ثبت کنید، کیفیت و امنیت را بررسی‌پذیر کنید و کار تیم یا عامل‌های هوش مصنوعی را قابل پیگیری نگه دارید، این مخزن نقطه شروعی برای ساخت روش کاری مناسب پروژه شماست.

> **این مخزن یک قالب (GitHub Template) است، نه یک نرم‌افزار آماده اجرا.** عمداً به زبان برنامه‌نویسی، فریم‌ورک، پایگاه داده، فضای ابری یا ابزار CI/CD خاصی وابسته نیست. فناوری مناسب باید با توجه به نیاز هر پروژه انتخاب و سپس این قالب متناسب با آن تنظیم شود.

## معرفی ساده: این مخزن چه مشکلی را حل می‌کند؟

در بسیاری از پروژه‌ها، هدف‌ها در گفتگوها می‌مانند، تصمیم‌ها ثبت نمی‌شوند، معلوم نیست چه کسی مسئول هر کار است، آزمون‌ها کامل نیستند و در پایان هم مشخص نیست چه چیزی واقعاً بررسی شده است. این قالب کمک می‌کند اطلاعات مهم پروژه در فایل‌ها و فرایندهای مشخص نگهداری شود تا اعضای تیم و ابزارهای هوش مصنوعی بتوانند با درک مشترک‌تری کار کنند.

با استفاده از این قالب می‌توانید روشن کنید:

- پروژه چرا ساخته می‌شود، چه هدفی دارد و محدوده آن چیست؟
- کاربران چه نیازهایی دارند و نتیجه قابل قبول چگونه تعریف می‌شود؟
- کارها، مسئولیت‌ها، وابستگی‌ها، زمان‌بندی و خطرها چگونه پیگیری می‌شوند؟
- چه فناوری‌هایی انتخاب شده‌اند و دلیل انتخاب آن‌ها چیست؟
- معماری و تصمیم‌های فنی کجا ثبت می‌شوند؟
- چه آزمون‌هایی لازم‌اند و نتیجه آن‌ها با چه مدرکی اثبات می‌شود؟
- امنیت، حریم خصوصی، داده‌ها، دسترسی‌ها و وابستگی‌های نرم‌افزاری چگونه مدیریت می‌شوند؟
- تغییرات چگونه بازبینی، تأیید، ادغام و در صورت نیاز بازگردانی می‌شوند؟
- عامل هوش مصنوعی باید از چه دستورالعمل‌هایی پیروی کند و کدام تصمیم‌ها به تأیید انسان نیاز دارند؟
- چه چیزی برای تحویل نهایی باید کامل و قابل اثبات باشد؟

خلاصه اینکه هدف، **مدیریت شفاف‌تر پروژه، همکاری منظم‌تر، تصمیم‌گیری مستند، کاهش خطا و قابل‌سنجش کردن کیفیت** است.

## امکانات و بخش‌های اصلی

### ۱. راهنمای مهندسی و هوش مصنوعی — AI_GUIDE.md

[AI_GUIDE.md](AI_GUIDE.md) مرجع اصلی قواعد مهندسی این مخزن است. این راهنما موضوعاتی مانند برنامه‌ریزی، معماری، کیفیت کد، بدهی فنی، امنیت، حریم خصوصی، مدیریت داده، آزمون، بازبینی کد، Git و GitHub، مستندسازی، CI/CD، مدیریت ریسک، تحویل و بهبود مستمر را پوشش می‌دهد.

به زبان ساده، راهنما به عامل هوش مصنوعی می‌گوید قبل از تغییر چه چیزهایی را بخواند و بررسی کند، چگونه کار را مرحله‌بندی کند، چه آزمون‌هایی را متناسب با پروژه در نظر بگیرد و چه زمانی باید برای تصمیم مهم از انسان تأیید بگیرد. همچنین اجازه نمی‌دهد کاری که اجرا یا بررسی نشده، موفق اعلام شود.

### ۲. نقطه شروع عامل‌های کدنویسی — AGENTS.md

[AGENTS.md](AGENTS.md) به عامل‌های کدنویسی می‌گوید از کجا شروع کنند: راهنمای اصلی و مستندات مرتبط را بخوانند، وضعیت واقعی مخزن را بررسی کنند، از حدس زدن فناوری‌ها خودداری کنند و فقط نتیجه‌هایی را گزارش دهند که واقعاً مشاهده و تأیید کرده‌اند.

### ۳. راه‌اندازی پروژه جدید

[چک‌لیست راه‌اندازی پروژه](docs/PROJECT_SETUP.md) مراحل استفاده از قالب را توضیح می‌دهد: ساخت مخزن جدید، تعریف هدف و محدوده، انتخاب فناوری، تنظیم GitHub، آماده‌سازی آزمون‌ها و شروع اولین تحویل.

[راهنمای کشف و انتخاب فناوری](docs/playbooks/STACK_BOOTSTRAP.md) کمک می‌کند قبل از انتخاب زبان، فریم‌ورک، پایگاه داده یا سرویس، نیازهای واقعی پروژه بررسی شوند. [فهرست الگوهای فناوری](docs/playbooks/STACK_PROFILE_CATALOG.md) نمونه‌های اختیاری برای حوزه‌های مختلف دارد؛ این نمونه‌ها انتخاب اجباری نیستند و چیزی را خودکار نصب یا فعال نمی‌کنند.

### ۴. کنترل‌های مهندسی و شواهد کیفیت

[ENGINEERING_CONTROLS.md](docs/ENGINEERING_CONTROLS.md) یک الگوی شروع برای ثبت الزامات و کنترل‌هاست: چه چیزی باید رعایت شود، مسئول آن کیست، چگونه بررسی می‌شود و مدرک نتیجه کجا نگهداری می‌شود.

[QUALITY_ASSURANCE.md](docs/QUALITY_ASSURANCE.md) روش ارزیابی کیفیت و شواهد را توضیح می‌دهد. [QUALITY_SCORECARD.md](docs/QUALITY_SCORECARD.md) ارزیابی ثبت‌شده همین قالب را نشان می‌دهد و [REPOSITORY_ASSURANCE.md](docs/REPOSITORY_ASSURANCE.md) شواهد و محدودیت‌های بررسی مخزن را ثبت می‌کند.

**توجه:** وجود چک‌لیست یا ماتریس به معنی اجرای کنترل یا دریافت گواهی انطباق نیست. هر کنترل باید متناسب با پروژه اجرا و با مدرک معتبر تأیید شود.

### ۵. معماری و تصمیم‌های فنی

[ARCHITECTURE.md](docs/ARCHITECTURE.md) برای ثبت نمای کلی معماری پروژه است. [قالب ADR](docs/decisions/ADR_TEMPLATE.md) کمک می‌کند تصمیم‌های مهم فنی همراه با مسئله، گزینه‌ها، دلیل انتخاب، پیامدها و وضعیت تأیید ثبت شوند.

### ۶. مشارکت و گردش کار GitHub

مخزن دارای الگوهای GitHub Issue برای گزارش خطا و پیشنهاد قابلیت، الگوی Pull Request و راهنمای [CONTRIBUTING.md](CONTRIBUTING.md) است. این اسناد به مشارکت‌کنندگان کمک می‌کنند تغییرات را با توضیح، بازبینی و بررسی‌های لازم ارائه کنند.

### ۷. امنیت و حریم خصوصی

[SECURITY.md](SECURITY.md) روش پایه گزارش خصوصی مشکلات امنیتی را توضیح می‌دهد. جزئیات آسیب‌پذیری، رمز عبور و اطلاعات حساس نباید در Issue عمومی منتشر شوند. تنظیمات امنیتی مدیریتی GitHub مانند قابلیت‌های اسکن و هشدار باید جداگانه بررسی شوند؛ وجود این سند به‌تنهایی فعال بودن آن قابلیت‌ها را ثابت نمی‌کند.

### ۸. اعتبارسنجی خودکار مستندات

اسکریپت‌های scripts/validate_docs.py و scripts/test_validate_docs.py برای اعتبارسنجی مستندات و آزمون خود اعتبارسنج وجود دارند. گردش‌کار GitHub Actions در .github/workflows/docs-validation.yml این بررسی‌ها را خودکار اجرا می‌کند.

این بررسی‌ها برای کیفیت مستندات و اسکریپت اعتبارسنج هستند؛ جایگزین آزمون نرم‌افزار محصول، بازبینی انسانی یا ارزیابی امنیتی کامل نیستند. چون این قالب برنامه اجرایی و فناوری از پیش انتخاب‌شده ندارد، آزمون‌های محصول باید در پروژه‌ای که از این قالب ساخته می‌شود اضافه شوند.

## چه چیزهایی در این مخزن آماده شده است؟

- ساختار پایه قالب عمومی مدیریت پروژه و مهندسی نرم‌افزار
- راهنمای جامع و الزام‌آور AI_GUIDE.md
- دستورالعمل شروع کار عامل‌های هوش مصنوعی در AGENTS.md
- چک‌لیست راه‌اندازی پروژه جدید
- راهنمای مستقل از فناوری برای کشف و انتخاب Stack
- فهرست الگوهای اختیاری فناوری برای حوزه‌های مختلف
- الگوی کنترل‌های مهندسی و ثبت شواهد
- استاندارد تضمین کیفیت، امتیازنامه کیفیت و گزارش اطمینان‌بخشی مخزن
- مستندات معماری و قالب ثبت تصمیم‌های معماری (ADR)
- الگوهای Issue و Pull Request در GitHub
- راهنمای مشارکت و سیاست امنیت
- اسکریپت اعتبارسنج مستندات و آزمون‌های آن
- گردش‌کار GitHub Actions برای بررسی خودکار مستندات
- محافظت شاخه اصلی و الزام بررسی CI که در تنظیمات مخزن بررسی شده‌اند

**مرز واقعیت را در نظر بگیرید:** این فهرست درباره فایل‌ها و تنظیمات مشاهده‌شده در همین قالب است. به معنی ساخته یا مستقر شدن یک محصول نرم‌افزاری، فعال بودن تمام قابلیت‌های امنیتی GitHub یا تأیید همه کنترل‌ها برای پروژه‌های آینده نیست.

## ساختار مخزن و کاربرد فایل‌ها

| فایل یا پوشه | توضیح ساده |
|---|---|
| AI_GUIDE.md | قواعد اصلی مهندسی و کار هوش مصنوعی |
| AGENTS.md | دستور شروع عامل‌های کدنویسی |
| README.md | معرفی و راهنمای استفاده از قالب |
| CONTRIBUTING.md | روش مشارکت، شاخه‌بندی و Pull Request |
| SECURITY.md | روش گزارش مشکلات امنیتی |
| CHANGELOG.md | تاریخچه تغییرات مهم |
| docs/PROJECT_SETUP.md | مراحل راه‌اندازی پروژه جدید |
| docs/ARCHITECTURE.md | مستندات معماری |
| docs/ENGINEERING_CONTROLS.md | کنترل‌ها، مسئولیت‌ها و شواهد |
| docs/QUALITY_ASSURANCE.md | روش تضمین و ارزیابی کیفیت |
| docs/QUALITY_SCORECARD.md | ارزیابی کیفیت ثبت‌شده قالب |
| docs/REPOSITORY_ASSURANCE.md | شواهد و محدودیت‌های بررسی مخزن |
| docs/POLICY_CONFLICT_RESOLUTION.md | روش حل تعارض دستورالعمل‌ها |
| docs/decisions/ADR_TEMPLATE.md | قالب ثبت تصمیم معماری |
| docs/playbooks/STACK_BOOTSTRAP.md | روش انتخاب فناوری |
| docs/playbooks/STACK_PROFILE_CATALOG.md | الگوهای اختیاری Stack |
| .github/ISSUE_TEMPLATE/ | قالب گزارش خطا و درخواست قابلیت |
| .github/PULL_REQUEST_TEMPLATE.md | قالب توضیح تغییرات |
| .github/CODEOWNERS | مالکیت و مسئولیت بازبینی فایل‌ها |
| .github/workflows/ | گردش‌کارهای خودکار GitHub Actions |
| scripts/ | اسکریپت‌ها و آزمون‌های اعتبارسنج مستندات |

## چطور از این قالب استفاده کنید؟

۱. در GitHub روی **Use this template** بزنید و یک مخزن جدید بسازید.  
۲. مخزن جدید را Clone کنید و فایل‌های راهنما را بخوانید.  
۳. نام، توضیحات، هدف، کاربران، محدوده و معیارهای پذیرش پروژه خود را مشخص کنید.  
۴. فناوری‌های مورد نیاز را با توجه به نیاز واقعی انتخاب کنید؛ این قالب هیچ فناوری خاصی را تحمیل نمی‌کند.  
۵. README، راهنمای مشارکت، مالکان فایل‌ها، ماتریس کنترل‌ها و تنظیمات GitHub را برای پروژه خودتان تغییر دهید.  
۶. آزمون‌ها، بررسی‌های امنیتی و گردش‌کار CI/CD مناسب فناوری و ریسک پروژه را اضافه و اجرا کنید.  
۷. نتایج واقعی، تصمیم‌ها و شواهد لازم را ثبت کنید و تأییدهای انسانی مورد نیاز را بگیرید.

برای شروع مرحله‌به‌مرحله، [چک‌لیست راه‌اندازی پروژه](docs/PROJECT_SETUP.md) را دنبال کنید.

## این قالب برای چه کسانی مناسب است؟

- مدیران پروژه و مدیران تحویل محصول
- توسعه‌دهندگان نرم‌افزار و مهندسان فنی
- تیم‌های کوچک، استارتاپ‌ها و تیم‌های سازمانی
- افرادی که می‌خواهند مخزن GitHub منظم و قابل نگهداری داشته باشند
- تیم‌هایی که از GitHub Issues، Pull Requests و GitHub Actions استفاده می‌کنند
- تیم‌هایی که از ابزارها و عامل‌های هوش مصنوعی در توسعه نرم‌افزار کمک می‌گیرند
- افرادی که به مستندسازی، مدیریت ریسک، امنیت، آزمون و کنترل کیفیت اهمیت می‌دهند

## کلیدواژه‌ها و موضوعات

مدیریت پروژه، قالب مدیریت پروژه، قالب پروژه نرم‌افزاری، مهندسی نرم‌افزار، توسعه نرم‌افزار، مدیریت چرخه عمر نرم‌افزار، مدیریت وظایف، برنامه‌ریزی پروژه، مدیریت ریسک، مستندسازی فنی، معماری نرم‌افزار، تضمین کیفیت، کنترل کیفیت، تست نرم‌افزار، امنیت نرم‌افزار، قالب GitHub، قالب آماده GitHub، GitHub Actions، Pull Request، Issue Template، عامل کدنویسی هوش مصنوعی، دستورالعمل مهندسی هوش مصنوعی، Software Project Management، Software Engineering Template، Project Delivery، Engineering Governance، Quality Assurance، AI Coding Agent، Technology-Agnostic Template.

## English overview

ProjectManagement is a reusable, technology-agnostic GitHub template for software project management, project delivery, software engineering, engineering governance, documentation, quality assurance, risk management, and AI-assisted development. It includes AI agent instructions, project setup checklists, stack discovery playbooks, engineering control and evidence templates, architecture decision records, GitHub issue and pull request templates, security guidance, and automated documentation validation. It is a starter template—not a ready-to-run application or a compliance certification—and must be adapted and verified for each new project.

## 中文简介

ProjectManagement 是一个可复用、技术栈无关的 GitHub 项目模板，用于软件项目管理、工程规范、项目交付、技术文档、质量保证、风险管理和 AI 辅助开发。模板包含 AI 编码代理指南、项目初始化清单、技术栈选择指南、工程控制与证据模板、架构决策记录、GitHub Issue 和 Pull Request 模板、安全说明以及自动化文档检查。它是可定制的起点，并非开箱即用的软件应用或合规认证。

## Descripción en español

ProjectManagement es una plantilla reutilizable de GitHub e independiente del stack tecnológico para la gestión de proyectos de software, prácticas de ingeniería, entrega de proyectos, documentación, aseguramiento de calidad, gestión de riesgos y desarrollo asistido por IA. Incluye instrucciones para agentes de IA, listas de configuración, guías para seleccionar tecnologías, controles de ingeniería, registros de decisiones de arquitectura, plantillas de Issues y Pull Requests, pautas de seguridad y validación automática de documentación. Es una base que debe adaptarse y verificarse para cada proyecto; no es una aplicación lista para ejecutar ni una certificación de cumplimiento.

## Beschreibung auf Deutsch

ProjectManagement ist eine wiederverwendbare, technologieunabhängige GitHub-Vorlage für Softwareprojektmanagement, Softwareentwicklung, Projektlieferung, technische Dokumentation, Qualitätssicherung, Risikomanagement und KI-gestützte Entwicklung. Sie enthält Anweisungen für KI-Agenten, Checklisten zur Projekteinrichtung, Leitfäden zur Technologieauswahl, Engineering-Kontrollen und Nachweise, Architekturentscheidungen, GitHub-Issue- und Pull-Request-Vorlagen, Sicherheitshinweise sowie eine automatisierte Dokumentationsprüfung. Die Vorlage muss für jedes neue Projekt angepasst und überprüft werden. Sie ist weder eine sofort ausführbare Anwendung noch eine Compliance-Zertifizierung.

---

## وضعیت، مالکیت و مجوز

این مخزن یک قالب عمومی است. اطلاعات اختصاصی هر پروژه—مانند مالک، وضعیت محصول، فناوری‌های انتخاب‌شده، روش نصب و اجرا، استقرار و مجوز—باید در مخزن ساخته‌شده از این قالب با اطلاعات واقعی جایگزین شوند. تا زمانی که مجوزی انتخاب و اضافه نشده است، مجوزی را برای این مخزن فرض نکنید.

## مشارکت

برای پیشنهاد تغییر یا گزارش مشکل، از GitHub Issues و Pull Requests استفاده کنید و ابتدا [CONTRIBUTING.md](CONTRIBUTING.md) را بخوانید.

## امنیت

برای گزارش مشکل امنیتی، دستورالعمل [SECURITY.md](SECURITY.md) را بخوانید. اطلاعات حساس و جزئیات آسیب‌پذیری را در Issue عمومی منتشر نکنید.
