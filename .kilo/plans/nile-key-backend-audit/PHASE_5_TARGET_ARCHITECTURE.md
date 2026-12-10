# Nile Key — Phase 5: Target Architecture (Proposed)

**الحالة:** Draft — مقترح للمراجعة؛ قرار الاعتماد النهائي للمالك.
**المرجع:** `MASTER_PLAN.md` (المرحلة 5) + نتائج المراحل 1–4.
**دلالات:** `[Current]` = الوضع المثبت، `[Proposed]` = مقترح، `[Owner Approval]` = قرار مطلوب.

## 1) مسؤوليات الوحدات التسع

### 1. Core & Configuration
- **الدور:** تهيئة التطبيق، الإعدادات، دورة الحياة، تسجيل مزودي المعرفة.
- **يدخل:** `main.py`, `config.py`, `db_adapter.py`, `database.py`, `base.py`, `exceptions.py`.
- **يخرج:** منطق الأعمال، الخدمات، الـRouters.

### 2. Authentication
- **الدور:** المصادقة/التفويض/الصلاحيات/الكوكيز/CSRF.
- **يدخل:** `auth.py`, `security.py`, `csrf.py`, `users.py`, `roles.py`.
- **يخرج:** DB، الخدمات.

### 3. Suppliers
- **الدور:** الموردون/الاعتمادات/المحاصيل.
- **يدخل:** `suppliers.py`, `supplier.py`, schemas.
- **يخرج:** DB المشترك.

### 4. Orders & Operations
- **الدور:** العملاء/الفواتير/الجمارك/الشحن/التصدير.
- **يدخل:** `customers.py`, `customer.py`, `invoice.py`, `customs.py`, `shipping/*`, `workflow.py`, `export_readiness.py`.
- **يخرج:** DB، Integrations.

### 5. Database
- **الدور:** الاتصال/المخطط/الترحيل.
- **يدخل:** `database.py`, `db_adapter.py`, `schema_registry.py`, `migrations.py`, `models`.
- **يخرج:** SQLite/PG، Alembic.

### 6. Integrations
- **الدور:** LLM/Google/SMTP/ETA/شحن/مصادر التجارة.
- **يدخل:** `llm/*`, `knowledge/*`, `eta/*`, `shipping/*clients`, `potential_customers.py`, `notification.py`.
- **يخرج:** خدمات خارجية.

### 7. Background Jobs
- **الدور:** المجدولون.
- **يدخل:** `eta_scheduler.py`, `shipping_scheduler.py`.
- **يخرج:** DB/Integrations.

### 8. WebSockets
- **الدور:** Avatar WS.
- **يدخل:** `avatar_ws.py`.
- **يخرج:** Core/Agent.

### 9. Reports & Files
- **الدور:** PDF/Excel/ملصقات/تخزين.
- **يدخل:** `shipping` labels, `document`, `trade_intelligence` PDF/CSV.
- **يخرج:** Object Storage (مقترح).

## 2) ربط النظام الحالي بالهيكل المقترح
| الوحدة | المجالات/الوظائف | القدرات |
|---|---|---|
| Core | 031 | DB/Adapter |
| Auth | 027 | Credentials/CSRF |
| Suppliers | 001/002 | — |
| Orders | 003/004/005/006/007/008/009/010/013/014 | Credentials/Audit |
| Database | 031 | — |
| Integrations | 014/017/018/021/026/032/036 | LLM/Knowledge/Credentials |
| Background | 026/030 | — |
| WebSockets | 029 | Memory/LLM |
| Reports | 008/011/012/018 | Storage |

**توضيح التداخل:**
- **FN-008/FN-018:** المالك Orders & Operations؛ Reports & Files مسؤولية مساندة (تخزين/PDF).
- **FN-014:** المالك Orders & Operations؛ Integrations مسؤولية مساندة (Knowledge/LLM).
- **FN-026:** المالك Orders & Operations (ميزة ETA)؛ Background Jobs مسؤولية تشغيل (المهام المجدولة).
- **FN-031:** المالك Core & Configuration (واجهة/DI)؛ Database مسؤولية مساندة (المخطط/الترحيل).

## 3) العلاقات بين الوحدات
- Core → كل الوحدات (DI).
- Auth → Core/DB.
- Orders → DB/Integrations/Reports.
- Integrations → Core/DB.
- Background → DB/Integrations.
- WS → Core/Agent.
- Reports → DB/Storage.
- لا ترابط دائري؛ DB مشترك.

## 4. هيكل المجلدات المقترح
```
backend/
  app/
    core/ (config, db_adapter, database, base, exceptions)
    auth/ (auth, security, csrf, users, roles)
    suppliers/ (router, service, schemas)
    orders/ (customers, invoice, customs, shipping, workflow, export_readiness)
    db/ (schema_registry, migrations, models)
    integrations/ (llm, knowledge, eta, shipping_clients, drive, smtp)
    background/ (eta_scheduler, shipping_scheduler)
    websockets/ (avatar_ws)
    reports/ (labels, documents, pdf)
```
- `[Proposed]` — لا نقل فعلي.

## 5. خطة الترحيل التدريجي
1. Core/DB (تثبيت المحوّل/المخطط).
2. Auth (توحيد).
3. Suppliers/Orders (نقل تدريجي).
4. Integrations/Background.
5. WebSockets/Reports.
- كل مرحلة `[Owner Approval]`، دون كسر.

## 6) المخاطر والضوابط
- من سجل المرحلة 4: 001/002/003/004/005/006/007/008/009/010/011/012/013/014/015.
- إعادة التنظيم قد تؤثر على 002/003/004/005/008/009.
- ضوابط: ترحيل تدريجي، اختبار، إبقاء الواجهات.

## 7) النقاط غير المحسومة
- اختيار الاستضافة/DB `[Owner Approval]`.
- توافق Memory/WS PG (008).
- Neon (009).
- Agent Router (010).
- add_workflow_item (011).
- FAOSTAT (014).
- `init_db` (001), الترحيل (013).

## ملاحظات
- `[Proposed]` — مقترح للمراجعة فقط.
- لا نقل/تطبيق.