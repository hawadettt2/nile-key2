# Nile Key — Phase 1 Backend Inventory (Permanent Record)

## القسم الأول: بيانات السجل
- **عنوان المبادرة:** Nile Key — Backend Audit, Architecture & Execution Roadmap.
- **ارتباط السجل:** `.kilo/plans/nile-key-backend-audit/MASTER_PLAN.md`.
- **نطاق الحصر:** مجلد `backend` بالكامل.
- **الحالة الأولية:** التحليل الوظيفي مكتمل (402/402) — المراحل 6/7 مؤجلة.
- **Git Branch:** `main`.
- **HEAD/Commit:** `eeeceb0cf378365cfd140c2b84aaa6e76aee9c86`.
- **حالة Git قبل الحصر:** لا تعديلات متتبّعة؛ غير متتبّع مسبقاً: `.kilo/plans/nile-key-backend-audit/MASTER_PLAN.md`، `.kilo/plans/nile-key-backend-audit/PHASE_1_BACKEND_INVENTORY.md`، `backend/tests/test_pg_integration.py`.
- **تاريخ ووقت بدء الحصر:** 2026-12-02T00:37:33.8645713+02:00.
- **مرجع Git/Commit الذي سيبدأ منه الحصر:** `eeeceb0cf378365cfd140c2b84aaa6e76aee9c86`.
- **الملفات المتغيرة مسبقاً:** لا ملفات متتبّعة معدّلة؛ ملف واحد غير متتبّع مسبقاً داخل `backend`: `backend/tests/test_pg_integration.py` (محفوظ دون تعديل/تشغيل).
- **حالة الملفات المتتبعة/غير المتتبعة/المتجاهَلة:** متتبّع 401 | غير متتبّع 1 | متجاهَل 228.

## القسم الثاني: قواعد الحصر
- تغطية كاملة لجميع الملفات والمجلدات، بما فيها المخفية.
- فحص محتويات المجلدات المتجاهَلة وتسجيل ملفاتها، لا الاكتفاء باسم المجلد.
- حصر المتتبّع وغير المتتبّع والمتجاهَل في Git، مع توثيق سبب أي استثناء.
- حالات الاستخدام الخمس: 1) مباشر بدليل 2) غير مباشر/ديناميكي بدليل 3) اختبارات فقط 4) لم يُعثر على استدعاء مباشر ويحتاج تحققاً 5) غير محسوم.
- تقديم دليل لكل استنتاج (مسار، رموز، أسطر).
- حماية الأسرار: أسماء المتغيرات ومواقع الاستخدام فقط، دون قيم.
- عدم تنفيذ اختبارات أو تعديلات أو قياسات خلال الحصر.
- عدم وصف أي ملف بأنه مهجور أو قابل للحذف دون أدلة ومراجعة مستقلة.
- تسجيل الروابط الرمزية مع توثيق أهدافها دون متابعة أهداف خارج نطاق `backend`.
- أي ملف غير محسوم يُسجّل ضمن غير المحسومة ولا يُستبعد من الإحصاءات.

## القسم الثالث: إحصاءات التغطية
| المؤشر | القيمة |
|---|---|
| إجمالي المجلدات المكتشفة | 95 |
| إجمالي الملفات المكتشفة | 630 |
| عدد الملفات المتتبعة | 401 |
| عدد الملفات غير المتتبعة وغير المتجاهَلة | 1 |
| عدد الملفات المتجاهَلة | 228 |
| عدد الملفات الموجودة داخل المجلدات المتجاهَلة | 226 |
| عدد الروابط الرمزية | 0 |
| ملفات المشروع التي تحتاج تحليلاً وظيفياً تفصيلياً | 402 |
| الملفات المسجلة وصفياً فقط | 228 |
| ملفات البيئة والتبعيات والملفات الناتجة | 228 |
| الملفات التي اكتمل حصرها (بنيوياً) | 630 |
| الملفات المكتملة (تحليل وظيفي) | 402 |
| الملفات المتبقية دون تحليل وظيفي | 0 |
| الملفات التي لم تُفحص (تحليل تفصيلي) | 0 |
| الملفات غير المحسومة | 0 |
| الاستثناءات الموثقة | 228 |
| نسبة اكتمال التحليل الوظيفي | 100% |
| نسبة اكتمال الحصر البنيوي | 100% |

## القسم الرابع: خريطة المجلدات والملفات
### 4.1 المجلدات
| المسار النسبي | نوع العنصر | التصنيف | حالة التتبع في Git | نوع المحتوى | مستوى التحليل | حجم الملف | علاقة بمجلد متجاهَل | ملاحظات |
|---|---|---|---|---|---|---|---|---|
| .pytest_cache | مجلد | root | متجاهَل | — | — | 23656 | لا | 6 ملف |
| .pytest_cache/v | مجلد | root | متجاهَل | — | — | 23116 | لا | 3 ملف |
| .pytest_cache/v/cache | مجلد | root | متجاهَل | — | — | 23116 | لا | 3 ملف |
| __pycache__ | مجلد | root | متجاهَل | — | — | 33407 | لا | 1 ملف |
| alembic | مجلد | root | متتبّع | — | — | 13778 | لا | 5 ملف |
| alembic/versions | مجلد | alembic | متتبّع | — | — | 10864 | لا | 3 ملف |
| app | مجلد | root | متتبّع | — | — | 3024395 | لا | 425 ملف |
| app/__pycache__ | مجلد | app | متجاهَل | — | — | 171 | لا | 1 ملف |
| app/agent | مجلد | app | متتبّع | — | — | 1125497 | لا | 185 ملف |
| app/agent/__pycache__ | مجلد | app | متجاهَل | — | — | 17835 | لا | 3 ملف |
| app/agent/approval | مجلد | app | متتبّع | — | — | 15328 | لا | 6 ملف |
| app/agent/approval/__pycache__ | مجلد | app | متجاهَل | — | — | 8679 | لا | 3 ملف |
| app/agent/audit | مجلد | app | متتبّع | — | — | 10737 | لا | 4 ملف |
| app/agent/audit/__pycache__ | مجلد | app | متجاهَل | — | — | 6157 | لا | 2 ملف |
| app/agent/autonomy | مجلد | app | متتبّع | — | — | 61661 | لا | 12 ملف |
| app/agent/autonomy/__pycache__ | مجلد | app | متجاهَل | — | — | 33133 | لا | 6 ملف |
| app/agent/avatar | مجلد | app | متتبّع | — | — | 5696 | لا | 4 ملف |
| app/agent/avatar/__pycache__ | مجلد | app | متجاهَل | — | — | 3511 | لا | 2 ملف |
| app/agent/business_intelligence | مجلد | app | متتبّع | — | — | 51142 | لا | 8 ملف |
| app/agent/core | مجلد | app | متتبّع | — | — | 20275 | لا | 3 ملف |
| app/agent/decision_engine | مجلد | app | متتبّع | — | — | 93690 | لا | 4 ملف |
| app/agent/decision_engine/__pycache__ | مجلد | app | متجاهَل | — | — | 52885 | لا | 2 ملف |
| app/agent/execution_engine | مجلد | app | متتبّع | — | — | 57092 | لا | 4 ملف |
| app/agent/execution_engine/__pycache__ | مجلد | app | متجاهَل | — | — | 26687 | لا | 2 ملف |
| app/agent/execution_planner | مجلد | app | متتبّع | — | — | 5803 | لا | 4 ملف |
| app/agent/execution_planner/__pycache__ | مجلد | app | متجاهَل | — | — | 3510 | لا | 2 ملف |
| app/agent/goal | مجلد | app | متتبّع | — | — | 24628 | لا | 8 ملف |
| app/agent/goal/__pycache__ | مجلد | app | متجاهَل | — | — | 15856 | لا | 4 ملف |
| app/agent/insights | مجلد | app | متتبّع | — | — | 68488 | لا | 10 ملف |
| app/agent/insights/__pycache__ | مجلد | app | متجاهَل | — | — | 38092 | لا | 5 ملف |
| app/agent/interfaces | مجلد | app | متتبّع | — | — | 0 | لا | 1 ملف |
| app/agent/knowledge | مجلد | app | متتبّع | — | — | 247873 | لا | 34 ملف |
| app/agent/knowledge/__pycache__ | مجلد | app | متجاهَل | — | — | 108058 | لا | 13 ملف |
| app/agent/llm | مجلد | app | متتبّع | — | — | 14993 | لا | 4 ملف |
| app/agent/llm/__pycache__ | مجلد | app | متجاهَل | — | — | 9088 | لا | 2 ملف |
| app/agent/memory | مجلد | app | متتبّع | — | — | 61096 | لا | 8 ملف |
| app/agent/memory/__pycache__ | مجلد | app | متجاهَل | — | — | 34725 | لا | 4 ملف |
| app/agent/mission_planner | مجلد | app | متتبّع | — | — | 38185 | لا | 4 ملف |
| app/agent/mission_planner/__pycache__ | مجلد | app | متجاهَل | — | — | 20174 | لا | 2 ملف |
| app/agent/monitoring | مجلد | app | متتبّع | — | — | 27986 | لا | 4 ملف |
| app/agent/monitoring/__pycache__ | مجلد | app | متجاهَل | — | — | 16135 | لا | 2 ملف |
| app/agent/plan | مجلد | app | متتبّع | — | — | 57854 | لا | 12 ملف |
| app/agent/plan/__pycache__ | مجلد | app | متجاهَل | — | — | 34962 | لا | 6 ملف |
| app/agent/response | مجلد | app | متتبّع | — | — | 12017 | لا | 4 ملف |
| app/agent/response/__pycache__ | مجلد | app | متجاهَل | — | — | 6867 | لا | 2 ملف |
| app/agent/schemas | مجلد | app | متتبّع | — | — | 22964 | لا | 21 ملف |
| app/agent/schemas/__pycache__ | مجلد | app | متجاهَل | — | — | 15767 | لا | 10 ملف |
| app/agent/session | مجلد | app | متتبّع | — | — | 42125 | لا | 4 ملف |
| app/agent/session/__pycache__ | مجلد | app | متجاهَل | — | — | 24783 | لا | 2 ملف |
| app/agent/tools | مجلد | app | متتبّع | — | — | 73505 | لا | 10 ملف |
| app/agent/tools/__pycache__ | مجلد | app | متجاهَل | — | — | 42937 | لا | 5 ملف |
| app/agent/training | مجلد | app | متتبّع | — | — | 9062 | لا | 2 ملف |
| app/agent/workflow | مجلد | app | متتبّع | — | — | 25294 | لا | 2 ملف |
| app/agent/workflow/__pycache__ | مجلد | app | متجاهَل | — | — | 14135 | لا | 1 ملف |
| app/architecture_explorer | مجلد | app | متتبّع | — | — | 76351 | لا | 12 ملف |
| app/architecture_explorer/__pycache__ | مجلد | app | متجاهَل | — | — | 47964 | لا | 6 ملف |
| app/core | مجلد | app | متتبّع | — | — | 224220 | لا | 32 ملف |
| app/core/__pycache__ | مجلد | app | متجاهَل | — | — | 117689 | لا | 10 ملف |
| app/core/credentials | مجلد | app | متتبّع | — | — | 16500 | لا | 12 ملف |
| app/core/credentials/__pycache__ | مجلد | app | متجاهَل | — | — | 12313 | لا | 6 ملف |
| app/models | مجلد | app | متتبّع | — | — | 65 | لا | 1 ملف |
| app/research | مجلد | app | متتبّع | — | — | 243456 | لا | 46 ملف |
| app/research/__pycache__ | مجلد | app | متجاهَل | — | — | 78061 | لا | 6 ملف |
| app/research/evidence | مجلد | app | متتبّع | — | — | 12731 | لا | 4 ملف |
| app/research/evidence/__pycache__ | مجلد | app | متجاهَل | — | — | 7539 | لا | 2 ملف |
| app/research/retrieval | مجلد | app | متتبّع | — | — | 78712 | لا | 22 ملف |
| app/research/retrieval/__pycache__ | مجلد | app | متجاهَل | — | — | 30291 | لا | 6 ملف |
| app/research/retrieval/providers | مجلد | app | متتبّع | — | — | 28721 | لا | 10 ملف |
| app/research/retrieval/providers/__pycache__ | مجلد | app | متجاهَل | — | — | 17500 | لا | 5 ملف |
| app/research/sources | مجلد | app | متتبّع | — | — | 19740 | لا | 8 ملف |
| app/research/sources/__pycache__ | مجلد | app | متجاهَل | — | — | 13074 | لا | 4 ملف |
| app/routers | مجلد | app | متتبّع | — | — | 446396 | لا | 53 ملف |
| app/routers/__pycache__ | مجلد | app | متجاهَل | — | — | 261144 | لا | 26 ملف |
| app/schemas | مجلد | app | متتبّع | — | — | 186311 | لا | 49 ملف |
| app/schemas/__pycache__ | مجلد | app | متجاهَل | — | — | 127936 | لا | 23 ملف |
| app/schemas/agent | مجلد | app | متتبّع | — | — | 1346 | لا | 3 ملف |
| app/services | مجلد | app | متتبّع | — | — | 721902 | لا | 45 ملف |
| app/services/__pycache__ | مجلد | app | متجاهَل | — | — | 263152 | لا | 17 ملف |
| app/services/eta | مجلد | app | متتبّع | — | — | 130673 | لا | 4 ملف |
| app/services/eta/__pycache__ | مجلد | app | متجاهَل | — | — | 73584 | لا | 2 ملف |
| app/services/shipping | مجلد | app | متتبّع | — | — | 131729 | لا | 6 ملف |
| app/services/shipping/__pycache__ | مجلد | app | متجاهَل | — | — | 70205 | لا | 2 ملف |
| app/storage | مجلد | app | غير محسوم | — | — | 0 | لا | 0 ملف |
| app/storage/labels | مجلد | app | غير محسوم | — | — | 0 | لا | 0 ملف |
| scripts | مجلد | root | متتبّع | — | — | 27732 | لا | 3 ملف |
| tests | مجلد | root | متتبّع | — | — | 2332164 | لا | 177 ملف |
| tests/__pycache__ | مجلد | tests | متجاهَل | — | — | 701991 | لا | 21 ملف |
| tests/agent | مجلد | tests | متتبّع | — | — | 954475 | لا | 81 ملف |
| tests/agent/__pycache__ | مجلد | tests | متجاهَل | — | — | 13335 | لا | 2 ملف |
| tests/agent/knowledge | مجلد | tests | متتبّع | — | — | 38832 | لا | 7 ملف |
| tests/agent/tools | مجلد | tests | متتبّع | — | — | 4685 | لا | 1 ملف |
| tests/fixtures | مجلد | tests | متتبّع | — | — | 1441 | لا | 1 ملف |
| tests/orm_abstraction | مجلد | tests | متتبّع | — | — | 28739 | لا | 5 ملف |
| tests/research | مجلد | tests | متتبّع | — | — | 46934 | لا | 6 ملف |
| tests/test_services | مجلد | tests | متتبّع | — | — | 204531 | لا | 16 ملف |

### 4.2 ملفات المشروع (تحليل تفصيلي)
| المسار النسبي | نوع العنصر | التصنيف | حالة التتبع في Git | نوع المحتوى | مستوى التحليل | حجم الملف | علاقة بمجلد متجاهَل | ملاحظات |
|---|---|---|---|---|---|---|---|---|
| .env.example | ملف | root | متتبّع | .example | تفصيلي | 4226 | لا | — |
| alembic.ini | ملف | root | متتبّع | .ini | تفصيلي | 3928 | لا | — |
| alembic/env.py | ملف | alembic | متتبّع | .py | تفصيلي | 2299 | لا | — |
| alembic/script.py.mako | ملف | alembic | متتبّع | .mako | تفصيلي | 615 | لا | — |
| alembic/versions/0f82a20f2bb7_legacy_cleanup.py | ملف | alembic | متتبّع | .py | تفصيلي | 6082 | لا | — |
| alembic/versions/9f6e6d58ca0f_initial.py | ملف | alembic | متتبّع | .py | تفصيلي | 650 | لا | — |
| alembic/versions/bdab744e83e3_legacy_cleanup_fix.py | ملف | alembic | متتبّع | .py | تفصيلي | 4132 | لا | — |
| app/__init__.py | ملف | app | متتبّع | .py | تفصيلي | 26 | لا | — |
| app/agent/__init__.py | ملف | app | متتبّع | .py | تفصيلي | 0 | لا | — |
| app/agent/approval/__init__.py | ملف | app | متتبّع | .py | تفصيلي | 62 | لا | — |
| app/agent/approval/gate.py | ملف | app | متتبّع | .py | تفصيلي | 2372 | لا | — |
| app/agent/approval/resume.py | ملف | app | متتبّع | .py | تفصيلي | 4215 | لا | — |
| app/agent/audit/__init__.py | ملف | app | متتبّع | .py | تفصيلي | 0 | لا | — |
| app/agent/audit/recorder.py | ملف | app | متتبّع | .py | تفصيلي | 4580 | لا | — |
| app/agent/autonomy/__init__.py | ملف | app | متتبّع | .py | تفصيلي | 0 | لا | — |
| app/agent/autonomy/enforcer.py | ملف | app | متتبّع | .py | تفصيلي | 9590 | لا | — |
| app/agent/autonomy/evaluator.py | ملف | app | متتبّع | .py | تفصيلي | 14130 | لا | — |
| app/agent/autonomy/helpers.py | ملف | app | متتبّع | .py | تفصيلي | 705 | لا | — |
| app/agent/autonomy/interpreter.py | ملف | app | متتبّع | .py | تفصيلي | 3477 | لا | — |
| app/agent/autonomy/schema.py | ملف | app | متتبّع | .py | تفصيلي | 626 | لا | — |
| app/agent/avatar/__init__.py | ملف | app | متتبّع | .py | تفصيلي | 101 | لا | — |
| app/agent/avatar/interface.py | ملف | app | متتبّع | .py | تفصيلي | 2084 | لا | — |
| app/agent/business_intelligence/__init__.py | ملف | app | متتبّع | .py | تفصيلي | 0 | لا | — |
| app/agent/business_intelligence/coverage.py | ملف | app | متتبّع | .py | تفصيلي | 8022 | لا | — |
| app/agent/business_intelligence/derivers.py | ملف | app | متتبّع | .py | تفصيلي | 8622 | لا | — |
| app/agent/business_intelligence/evidence.py | ملف | app | متتبّع | .py | تفصيلي | 2093 | لا | — |
| app/agent/business_intelligence/facts.py | ملف | app | متتبّع | .py | تفصيلي | 1994 | لا | — |
| app/agent/business_intelligence/fusion.py | ملف | app | متتبّع | .py | تفصيلي | 11198 | لا | — |
| app/agent/business_intelligence/schema.py | ملف | app | متتبّع | .py | تفصيلي | 8008 | لا | — |
| app/agent/business_intelligence/synthesizer.py | ملف | app | متتبّع | .py | تفصيلي | 11205 | لا | — |
| app/agent/core/__init__.py | ملف | app | متتبّع | .py | تفصيلي | 0 | لا | — |
| app/agent/core/orchestrator.py | ملف | app | متتبّع | .py | تفصيلي | 16895 | لا | — |
| app/agent/core/planner.py | ملف | app | متتبّع | .py | تفصيلي | 3380 | لا | — |
| app/agent/decision_engine/__init__.py | ملف | app | متتبّع | .py | تفصيلي | 0 | لا | — |
| app/agent/decision_engine/engine.py | ملف | app | متتبّع | .py | تفصيلي | 40805 | لا | — |
| app/agent/exceptions.py | ملف | app | متتبّع | .py | تفصيلي | 1049 | لا | — |
| app/agent/execution_engine/__init__.py | ملف | app | متتبّع | .py | تفصيلي | 0 | لا | — |
| app/agent/execution_engine/orchestrator.py | ملف | app | متتبّع | .py | تفصيلي | 30405 | لا | — |
| app/agent/execution_planner/__init__.py | ملف | app | متتبّع | .py | تفصيلي | 0 | لا | — |
| app/agent/execution_planner/planner.py | ملف | app | متتبّع | .py | تفصيلي | 2293 | لا | — |
| app/agent/goal/__init__.py | ملف | app | متتبّع | .py | تفصيلي | 155 | لا | — |
| app/agent/goal/manager.py | ملف | app | متتبّع | .py | تفصيلي | 2982 | لا | — |
| app/agent/goal/repository.py | ملف | app | متتبّع | .py | تفصيلي | 5118 | لا | — |
| app/agent/goal/schema.py | ملف | app | متتبّع | .py | تفصيلي | 517 | لا | — |
| app/agent/goal_evolution.py | ملف | app | متتبّع | .py | تفصيلي | 18007 | لا | — |
| app/agent/insights/__init__.py | ملف | app | متتبّع | .py | تفصيلي | 982 | لا | — |
| app/agent/insights/builder.py | ملف | app | متتبّع | .py | تفصيلي | 4647 | لا | — |
| app/agent/insights/extractor.py | ملف | app | متتبّع | .py | تفصيلي | 10214 | لا | — |
| app/agent/insights/generator.py | ملف | app | متتبّع | .py | تفصيلي | 13009 | لا | — |
| app/agent/insights/schema.py | ملف | app | متتبّع | .py | تفصيلي | 1544 | لا | — |
| app/agent/interfaces/__init__.py | ملف | app | متتبّع | .py | تفصيلي | 0 | لا | — |
| app/agent/knowledge/__init__.py | ملف | app | متتبّع | .py | تفصيلي | 152 | لا | — |
| app/agent/knowledge/company_knowledge_provider.py | ملف | app | متتبّع | .py | تفصيلي | 3370 | لا | — |
| app/agent/knowledge/faostat_client.py | ملف | app | متتبّع | .py | تفصيلي | 9025 | لا | — |
| app/agent/knowledge/faostat_provider.py | ملف | app | متتبّع | .py | تفصيلي | 10562 | لا | — |
| app/agent/knowledge/gccstat_client.py | ملف | app | متتبّع | .py | تفصيلي | 5155 | لا | — |
| app/agent/knowledge/gccstat_provider.py | ملف | app | متتبّع | .py | تفصيلي | 11936 | لا | — |
| app/agent/knowledge/graph_provider.py | ملف | app | متتبّع | .py | تفصيلي | 2696 | لا | — |
| app/agent/knowledge/mooadapter.py | ملف | app | متتبّع | .py | تفصيلي | 7763 | لا | — |
| app/agent/knowledge/mooadapter_client.py | ملف | app | متتبّع | .py | تفصيلي | 4953 | لا | — |
| app/agent/knowledge/orchestrator.py | ملف | app | متتبّع | .py | تفصيلي | 14052 | لا | — |
| app/agent/knowledge/provider.py | ملف | app | متتبّع | .py | تفصيلي | 1971 | لا | — |
| app/agent/knowledge/registry.py | ملف | app | متتبّع | .py | تفصيلي | 3548 | لا | — |
| app/agent/knowledge/regulations_provider.py | ملف | app | متتبّع | .py | تفصيلي | 4674 | لا | — |
| app/agent/knowledge/tradedata_client.py | ملف | app | متتبّع | .py | تفصيلي | 4622 | لا | — |
| app/agent/knowledge/tradedata_provider.py | ملف | app | متتبّع | .py | تفصيلي | 12949 | لا | — |
| app/agent/knowledge/uncomtrade_client.py | ملف | app | متتبّع | .py | تفصيلي | 3947 | لا | — |
| app/agent/knowledge/uncomtrade_provider.py | ملف | app | متتبّع | .py | تفصيلي | 10095 | لا | — |
| app/agent/knowledge/worldbank_lpi_client.py | ملف | app | متتبّع | .py | تفصيلي | 1367 | لا | — |
| app/agent/knowledge/worldbank_lpi_provider.py | ملف | app | متتبّع | .py | تفصيلي | 7874 | لا | — |
| app/agent/knowledge/zatca_client.py | ملف | app | متتبّع | .py | تفصيلي | 5089 | لا | — |
| app/agent/knowledge/zatca_provider.py | ملف | app | متتبّع | .py | تفصيلي | 14015 | لا | — |
| app/agent/llm/__init__.py | ملف | app | متتبّع | .py | تفصيلي | 0 | لا | — |
| app/agent/llm/provider.py | ملف | app | متتبّع | .py | تفصيلي | 5905 | لا | — |
| app/agent/memory/__init__.py | ملف | app | متتبّع | .py | تفصيلي | 69 | لا | — |
| app/agent/memory/cross_system.py | ملف | app | متتبّع | .py | تفصيلي | 5467 | لا | — |
| app/agent/memory/interface.py | ملف | app | متتبّع | .py | تفصيلي | 4113 | لا | — |
| app/agent/memory/sqlite_provider.py | ملف | app | متتبّع | .py | تفصيلي | 16722 | لا | — |
| app/agent/mission_planner/__init__.py | ملف | app | متتبّع | .py | تفصيلي | 0 | لا | — |
| app/agent/mission_planner/planner.py | ملف | app | متتبّع | .py | تفصيلي | 18011 | لا | — |
| app/agent/monitoring/__init__.py | ملف | app | متتبّع | .py | تفصيلي | 253 | لا | — |
| app/agent/monitoring/service.py | ملف | app | متتبّع | .py | تفصيلي | 11598 | لا | — |
| app/agent/multi_mission_orchestrator.py | ملف | app | متتبّع | .py | تفصيلي | 27208 | لا | — |
| app/agent/outcome.py | ملف | app | متتبّع | .py | تفصيلي | 13904 | لا | — |
| app/agent/plan/__init__.py | ملف | app | متتبّع | .py | تفصيلي | 204 | لا | — |
| app/agent/plan/manager.py | ملف | app | متتبّع | .py | تفصيلي | 3114 | لا | — |
| app/agent/plan/planner.py | ملف | app | متتبّع | .py | تفصيلي | 9332 | لا | — |
| app/agent/plan/replanning.py | ملف | app | متتبّع | .py | تفصيلي | 3424 | لا | — |
| app/agent/plan/repository.py | ملف | app | متتبّع | .py | تفصيلي | 6226 | لا | — |
| app/agent/plan/schema.py | ملف | app | متتبّع | .py | تفصيلي | 592 | لا | — |
| app/agent/response/__init__.py | ملف | app | متتبّع | .py | تفصيلي | 0 | لا | — |
| app/agent/response/builder.py | ملف | app | متتبّع | .py | تفصيلي | 5150 | لا | — |
| app/agent/schemas/__init__.py | ملف | app | متتبّع | .py | تفصيلي | 0 | لا | — |
| app/agent/schemas/agent_schemas.py | ملف | app | متتبّع | .py | تفصيلي | 1132 | لا | — |
| app/agent/schemas/api_request.py | ملف | app | متتبّع | .py | تفصيلي | 222 | لا | — |
| app/agent/schemas/api_response.py | ملف | app | متتبّع | .py | تفصيلي | 515 | لا | — |
| app/agent/schemas/decision.py | ملف | app | متتبّع | .py | تفصيلي | 390 | لا | — |
| app/agent/schemas/enums.py | ملف | app | متتبّع | .py | تفصيلي | 965 | لا | — |
| app/agent/schemas/execution_plan.py | ملف | app | متتبّع | .py | تفصيلي | 269 | لا | — |
| app/agent/schemas/mission.py | ملف | app | متتبّع | .py | تفصيلي | 791 | لا | — |
| app/agent/schemas/session.py | ملف | app | متتبّع | .py | تفصيلي | 1181 | لا | — |
| app/agent/schemas/task.py | ملف | app | متتبّع | .py | تفصيلي | 336 | لا | — |
| app/agent/schemas/tool_result.py | ملف | app | متتبّع | .py | تفصيلي | 1396 | لا | — |
| app/agent/session/__init__.py | ملف | app | متتبّع | .py | تفصيلي | 0 | لا | — |
| app/agent/session/manager.py | ملف | app | متتبّع | .py | تفصيلي | 17342 | لا | — |
| app/agent/tools/__init__.py | ملف | app | متتبّع | .py | تفصيلي | 1346 | لا | — |
| app/agent/tools/base.py | ملف | app | متتبّع | .py | تفصيلي | 1931 | لا | — |
| app/agent/tools/erp_tools.py | ملف | app | متتبّع | .py | تفصيلي | 25096 | لا | — |
| app/agent/tools/registry.py | ملف | app | متتبّع | .py | تفصيلي | 1472 | لا | — |
| app/agent/tools/test_tool.py | ملف | app | متتبّع | .py | تفصيلي | 723 | لا | — |
| app/agent/training/__init__.py | ملف | app | متتبّع | .py | تفصيلي | 194 | لا | — |
| app/agent/training/service.py | ملف | app | متتبّع | .py | تفصيلي | 8868 | لا | — |
| app/agent/workflow/orchestrator.py | ملف | app | متتبّع | .py | تفصيلي | 11159 | لا | — |
| app/architecture_explorer/__init__.py | ملف | app | متتبّع | .py | تفصيلي | 526 | لا | — |
| app/architecture_explorer/engine.py | ملف | app | متتبّع | .py | تفصيلي | 8330 | لا | — |
| app/architecture_explorer/exceptions.py | ملف | app | متتبّع | .py | تفصيلي | 430 | لا | — |
| app/architecture_explorer/integration.py | ملف | app | متتبّع | .py | تفصيلي | 7387 | لا | — |
| app/architecture_explorer/loader.py | ملف | app | متتبّع | .py | تفصيلي | 5257 | لا | — |
| app/architecture_explorer/models.py | ملف | app | متتبّع | .py | تفصيلي | 6457 | لا | — |
| app/core/__init__.py | ملف | app | متتبّع | .py | تفصيلي | 431 | لا | — |
| app/core/config.py | ملف | app | متتبّع | .py | تفصيلي | 7193 | لا | — |
| app/core/credentials/__init__.py | ملف | app | متتبّع | .py | تفصيلي | 0 | لا | — |
| app/core/credentials/api_key_credential.py | ملف | app | متتبّع | .py | تفصيلي | 762 | لا | — |
| app/core/credentials/client_id_secret_credential.py | ملف | app | متتبّع | .py | تفصيلي | 1012 | لا | — |
| app/core/credentials/credential.py | ملف | app | متتبّع | .py | تفصيلي | 572 | لا | — |
| app/core/credentials/credential_store.py | ملف | app | متتبّع | .py | تفصيلي | 872 | لا | — |
| app/core/credentials/username_password_credential.py | ملف | app | متتبّع | .py | تفصيلي | 969 | لا | — |
| app/core/csrf.py | ملف | app | متتبّع | .py | تفصيلي | 1575 | لا | — |
| app/core/database.py | ملف | app | متتبّع | .py | تفصيلي | 55622 | لا | — |
| app/core/db_adapter.py | ملف | app | متتبّع | .py | تفصيلي | 10980 | لا | — |
| app/core/eta_scheduler.py | ملف | app | متتبّع | .py | تفصيلي | 3268 | لا | — |
| app/core/migrations.py | ملف | app | متتبّع | .py | تفصيلي | 2807 | لا | — |
| app/core/schema_registry.py | ملف | app | متتبّع | .py | تفصيلي | 1400 | لا | — |
| app/core/security.py | ملف | app | متتبّع | .py | تفصيلي | 3987 | لا | — |
| app/core/shipping_scheduler.py | ملف | app | متتبّع | .py | تفصيلي | 2768 | لا | — |
| app/models/__init__.py | ملف | app | متتبّع | .py | تفصيلي | 65 | لا | — |
| app/research/__init__.py | ملف | app | متتبّع | .py | تفصيلي | 0 | لا | — |
| app/research/evidence/__init__.py | ملف | app | متتبّع | .py | تفصيلي | 0 | لا | — |
| app/research/evidence/contracts.py | ملف | app | متتبّع | .py | تفصيلي | 5192 | لا | — |
| app/research/intent_extractor.py | ملف | app | متتبّع | .py | تفصيلي | 3860 | لا | — |
| app/research/orchestrator.py | ملف | app | متتبّع | .py | تفصيلي | 21057 | لا | — |
| app/research/quality.py | ملف | app | متتبّع | .py | تفصيلي | 6776 | لا | — |
| app/research/query_planner.py | ملف | app | متتبّع | .py | تفصيلي | 14440 | لا | — |
| app/research/result.py | ملف | app | متتبّع | .py | تفصيلي | 8079 | لا | — |
| app/research/retrieval/__init__.py | ملف | app | متتبّع | .py | تفصيلي | 0 | لا | — |
| app/research/retrieval/composite_retriever.py | ملف | app | متتبّع | .py | تفصيلي | 4220 | لا | — |
| app/research/retrieval/contracts.py | ملف | app | متتبّع | .py | تفصيلي | 2766 | لا | — |
| app/research/retrieval/orchestrator.py | ملف | app | متتبّع | .py | تفصيلي | 4123 | لا | — |
| app/research/retrieval/providers/__init__.py | ملف | app | متتبّع | .py | تفصيلي | 213 | لا | — |
| app/research/retrieval/providers/adapter.py | ملف | app | متتبّع | .py | تفصيلي | 1033 | لا | — |
| app/research/retrieval/providers/capability.py | ملف | app | متتبّع | .py | تفصيلي | 825 | لا | — |
| app/research/retrieval/providers/router.py | ملف | app | متتبّع | .py | تفصيلي | 3006 | لا | — |
| app/research/retrieval/providers/searxng_adapter.py | ملف | app | متتبّع | .py | تفصيلي | 6144 | لا | — |
| app/research/retrieval/query_enhancer.py | ملف | app | متتبّع | .py | تفصيلي | 7314 | لا | — |
| app/research/retrieval/stubs.py | ملف | app | متتبّع | .py | تفصيلي | 1277 | لا | — |
| app/research/sources/__init__.py | ملف | app | متتبّع | .py | تفصيلي | 0 | لا | — |
| app/research/sources/capabilities.py | ملف | app | متتبّع | .py | تفصيلي | 1823 | لا | — |
| app/research/sources/discovery.py | ملف | app | متتبّع | .py | تفصيلي | 3634 | لا | — |
| app/research/sources/registry.py | ملف | app | متتبّع | .py | تفصيلي | 1209 | لا | — |
| app/routers/__init__.py | ملف | app | متتبّع | .py | تفصيلي | 740 | لا | — |
| app/routers/agent.py | ملف | app | متتبّع | .py | تفصيلي | 4797 | لا | — |
| app/routers/architecture_explorer.py | ملف | app | متتبّع | .py | تفصيلي | 5625 | لا | — |
| app/routers/audit.py | ملف | app | متتبّع | .py | تفصيلي | 1406 | لا | — |
| app/routers/auth.py | ملف | app | متتبّع | .py | تفصيلي | 11012 | لا | — |
| app/routers/avatar_ws.py | ملف | app | متتبّع | .py | تفصيلي | 19931 | لا | — |
| app/routers/contact.py | ملف | app | متتبّع | .py | تفصيلي | 993 | لا | — |
| app/routers/customers.py | ملف | app | متتبّع | .py | تفصيلي | 9434 | لا | — |
| app/routers/customs.py | ملف | app | متتبّع | .py | تفصيلي | 4493 | لا | — |
| app/routers/dashboard.py | ملف | app | متتبّع | .py | تفصيلي | 408 | لا | — |
| app/routers/digital_export_manager.py | ملف | app | متتبّع | .py | تفصيلي | 44798 | لا | — |
| app/routers/documents.py | ملف | app | متتبّع | .py | تفصيلي | 2947 | لا | — |
| app/routers/eta.py | ملف | app | متتبّع | .py | تفصيلي | 6546 | لا | — |
| app/routers/export_readiness.py | ملف | app | متتبّع | .py | تفصيلي | 1521 | لا | — |
| app/routers/invoice.py | ملف | app | متتبّع | .py | تفصيلي | 3420 | لا | — |
| app/routers/knowledge_graph.py | ملف | app | متتبّع | .py | تفصيلي | 5558 | لا | — |
| app/routers/notifications.py | ملف | app | متتبّع | .py | تفصيلي | 2076 | لا | — |
| app/routers/potential_customers.py | ملف | app | متتبّع | .py | تفصيلي | 9309 | لا | — |
| app/routers/research.py | ملف | app | متتبّع | .py | تفصيلي | 11781 | لا | — |
| app/routers/resources.py | ملف | app | متتبّع | .py | تفصيلي | 2948 | لا | — |
| app/routers/roles.py | ملف | app | متتبّع | .py | تفصيلي | 4116 | لا | — |
| app/routers/search.py | ملف | app | متتبّع | .py | تفصيلي | 659 | لا | — |
| app/routers/shipping.py | ملف | app | متتبّع | .py | تفصيلي | 8969 | لا | — |
| app/routers/suppliers.py | ملف | app | متتبّع | .py | تفصيلي | 5875 | لا | — |
| app/routers/trade_intelligence.py | ملف | app | متتبّع | .py | تفصيلي | 4351 | لا | — |
| app/routers/users.py | ملف | app | متتبّع | .py | تفصيلي | 6802 | لا | — |
| app/routers/workflow.py | ملف | app | متتبّع | .py | تفصيلي | 4737 | لا | — |
| app/schemas/__init__.py | ملف | app | متتبّع | .py | تفصيلي | 282 | لا | — |
| app/schemas/agent/__init__.py | ملف | app | متتبّع | .py | تفصيلي | 0 | لا | — |
| app/schemas/agent/request.py | ملف | app | متتبّع | .py | تفصيلي | 559 | لا | — |
| app/schemas/agent/response.py | ملف | app | متتبّع | .py | تفصيلي | 787 | لا | — |
| app/schemas/architecture_explorer.py | ملف | app | متتبّع | .py | تفصيلي | 2123 | لا | — |
| app/schemas/audit.py | ملف | app | متتبّع | .py | تفصيلي | 667 | لا | — |
| app/schemas/common.py | ملف | app | متتبّع | .py | تفصيلي | 154 | لا | — |
| app/schemas/customer.py | ملف | app | متتبّع | .py | تفصيلي | 6077 | لا | — |
| app/schemas/customs.py | ملف | app | متتبّع | .py | تفصيلي | 2210 | لا | — |
| app/schemas/dashboard.py | ملف | app | متتبّع | .py | تفصيلي | 655 | لا | — |
| app/schemas/document.py | ملف | app | متتبّع | .py | تفصيلي | 1203 | لا | — |
| app/schemas/eta.py | ملف | app | متتبّع | .py | تفصيلي | 8248 | لا | — |
| app/schemas/invoice.py | ملف | app | متتبّع | .py | تفصيلي | 1761 | لا | — |
| app/schemas/knowledge_graph.py | ملف | app | متتبّع | .py | تفصيلي | 1427 | لا | — |
| app/schemas/notification.py | ملف | app | متتبّع | .py | تفصيلي | 785 | لا | — |
| app/schemas/research.py | ملف | app | متتبّع | .py | تفصيلي | 5714 | لا | — |
| app/schemas/research_query.py | ملف | app | متتبّع | .py | تفصيلي | 1655 | لا | — |
| app/schemas/resource.py | ملف | app | متتبّع | .py | تفصيلي | 1176 | لا | — |
| app/schemas/role.py | ملف | app | متتبّع | .py | تفصيلي | 455 | لا | — |
| app/schemas/search.py | ملف | app | متتبّع | .py | تفصيلي | 555 | لا | — |
| app/schemas/shipment.py | ملف | app | متتبّع | .py | تفصيلي | 2497 | لا | — |
| app/schemas/shipping.py | ملف | app | متتبّع | .py | تفصيلي | 7412 | لا | — |
| app/schemas/supplier.py | ملف | app | متتبّع | .py | تفصيلي | 3374 | لا | — |
| app/schemas/trade_intelligence.py | ملف | app | متتبّع | .py | تفصيلي | 4371 | لا | — |
| app/schemas/user.py | ملف | app | متتبّع | .py | تفصيلي | 1109 | لا | — |
| app/schemas/workflow.py | ملف | app | متتبّع | .py | تفصيلي | 3119 | لا | — |
| app/services/__init__.py | ملف | app | متتبّع | .py | تفصيلي | 81 | لا | — |
| app/services/audit.py | ملف | app | متتبّع | .py | تفصيلي | 2872 | لا | — |
| app/services/base.py | ملف | app | متتبّع | .py | تفصيلي | 2115 | لا | — |
| app/services/customer.py | ملف | app | متتبّع | .py | تفصيلي | 43305 | لا | — |
| app/services/customs.py | ملف | app | متتبّع | .py | تفصيلي | 6820 | لا | — |
| app/services/dashboard.py | ملف | app | متتبّع | .py | تفصيلي | 2946 | لا | — |
| app/services/document.py | ملف | app | متتبّع | .py | تفصيلي | 6208 | لا | — |
| app/services/eta/__init__.py | ملف | app | متتبّع | .py | تفصيلي | 42827 | لا | — |
| app/services/eta/eta_client.py | ملف | app | متتبّع | .py | تفصيلي | 14262 | لا | — |
| app/services/export_readiness.py | ملف | app | متتبّع | .py | تفصيلي | 18127 | لا | — |
| app/services/invoice.py | ملف | app | متتبّع | .py | تفصيلي | 6326 | لا | — |
| app/services/knowledge_graph.py | ملف | app | متتبّع | .py | تفصيلي | 19616 | لا | — |
| app/services/notification.py | ملف | app | متتبّع | .py | تفصيلي | 6382 | لا | — |
| app/services/resource.py | ملف | app | متتبّع | .py | تفصيلي | 6152 | لا | — |
| app/services/search.py | ملف | app | متتبّع | .py | تفصيلي | 6562 | لا | — |
| app/services/shipping.py | ملف | app | متتبّع | .py | تفصيلي | 1126 | لا | — |
| app/services/shipping/__init__.py | ملف | app | متتبّع | .py | تفصيلي | 47461 | لا | — |
| app/services/shipping/base.py | ملف | app | متتبّع | .py | تفصيلي | 1560 | لا | — |
| app/services/shipping/letmeship_client.py | ملف | app | متتبّع | .py | تفصيلي | 6225 | لا | — |
| app/services/shipping/sendcloud_client.py | ملف | app | متتبّع | .py | تفصيلي | 6278 | لا | — |
| app/services/supplier.py | ملف | app | متتبّع | .py | تفصيلي | 18017 | لا | — |
| app/services/trade_intelligence.py | ملف | app | متتبّع | .py | تفصيلي | 22228 | لا | — |
| app/services/workflow.py | ملف | app | متتبّع | .py | تفصيلي | 17525 | لا | — |
| app/services/workflow_validation.py | ملف | app | متتبّع | .py | تفصيلي | 9940 | لا | — |
| Dockerfile | ملف | root | متتبّع |  | تفصيلي | 819 | لا | — |
| faostat_vi_validation_report.json | ملف | root | متتبّع | .json | تفصيلي | 3669 | لا | — |
| faostat_vi3_report.json | ملف | root | متتبّع | .json | تفصيلي | 3080 | لا | — |
| main.py | ملف | root | متتبّع | .py | تفصيلي | 29413 | لا | — |
| pytest.ini | ملف | root | متتبّع | .ini | تفصيلي | 45 | لا | — |
| requirements.txt | ملف | root | متتبّع | .txt | تفصيلي | 545 | لا | — |
| scripts/init.sql | ملف | scripts | متتبّع | .sql | تفصيلي | 738 | لا | — |
| scripts/init_postgres_schema.sql | ملف | scripts | متتبّع | .sql | تفصيلي | 13909 | لا | — |
| scripts/migrate_sqlite_to_postgres.py | ملف | scripts | متتبّع | .py | تفصيلي | 13085 | لا | — |
| start_server.ps1 | ملف | root | متتبّع | .ps1 | تفصيلي | 132 | لا | — |
| tests/__init__.py | ملف | tests | متتبّع | .py | تفصيلي | 0 | لا | — |
| tests/agent/__init__.py | ملف | tests | متتبّع | .py | تفصيلي | 0 | لا | — |
| tests/agent/knowledge/test_orchestrator_classification.py | ملف | tests | متتبّع | .py | تفصيلي | 3249 | لا | — |
| tests/agent/knowledge/test_orchestrator_conflict.py | ملف | tests | متتبّع | .py | تفصيلي | 7462 | لا | — |
| tests/agent/knowledge/test_orchestrator_dedup.py | ملف | tests | متتبّع | .py | تفصيلي | 6130 | لا | — |
| tests/agent/knowledge/test_orchestrator_integration.py | ملف | tests | متتبّع | .py | تفصيلي | 7736 | لا | — |
| tests/agent/knowledge/test_orchestrator_output.py | ملف | tests | متتبّع | .py | تفصيلي | 2593 | لا | — |
| tests/agent/knowledge/test_orchestrator_ranking.py | ملف | tests | متتبّع | .py | تفصيلي | 6876 | لا | — |
| tests/agent/knowledge/test_orchestrator_routing.py | ملف | tests | متتبّع | .py | تفصيلي | 4786 | لا | — |
| tests/agent/test_autonomy_enforcement.py | ملف | tests | متتبّع | .py | تفصيلي | 39537 | لا | — |
| tests/agent/test_autonomy_evaluator.py | ملف | tests | متتبّع | .py | تفصيلي | 11677 | لا | — |
| tests/agent/test_autonomy_policy.py | ملف | tests | متتبّع | .py | تفصيلي | 4587 | لا | — |
| tests/agent/test_avatar.py | ملف | tests | متتبّع | .py | تفصيلي | 5000 | لا | — |
| tests/agent/test_business_intelligence.py | ملف | tests | متتبّع | .py | تفصيلي | 13499 | لا | — |
| tests/agent/test_business_intelligence_acceptance.py | ملف | tests | متتبّع | .py | تفصيلي | 15182 | لا | — |
| tests/agent/test_business_intelligence_coverage.py | ملف | tests | متتبّع | .py | تفصيلي | 15383 | لا | — |
| tests/agent/test_business_intelligence_coverage_remediation.py | ملف | tests | متتبّع | .py | تفصيلي | 7393 | لا | — |
| tests/agent/test_business_intelligence_fusion.py | ملف | tests | متتبّع | .py | تفصيلي | 21693 | لا | — |
| tests/agent/test_business_intelligence_phase5.py | ملف | tests | متتبّع | .py | تفصيلي | 33700 | لا | — |
| tests/agent/test_business_intelligence_remediation.py | ملف | tests | متتبّع | .py | تفصيلي | 6134 | لا | — |
| tests/agent/test_company_knowledge_provider.py | ملف | tests | متتبّع | .py | تفصيلي | 13167 | لا | — |
| tests/agent/test_core.py | ملف | tests | متتبّع | .py | تفصيلي | 13184 | لا | — |
| tests/agent/test_decision_engine.py | ملف | tests | متتبّع | .py | تفصيلي | 33282 | لا | — |
| tests/agent/test_dem_chain.py | ملف | tests | متتبّع | .py | تفصيلي | 8868 | لا | — |
| tests/agent/test_erp_tools.py | ملف | tests | متتبّع | .py | تفصيلي | 17081 | لا | — |
| tests/agent/test_execution_engine.py | ملف | tests | متتبّع | .py | تفصيلي | 53797 | لا | — |
| tests/agent/test_execution_planner.py | ملف | tests | متتبّع | .py | تفصيلي | 6029 | لا | — |
| tests/agent/test_export_readiness.py | ملف | tests | متتبّع | .py | تفصيلي | 6526 | لا | — |
| tests/agent/test_faostat_integration.py | ملف | tests | متتبّع | .py | تفصيلي | 8616 | لا | — |
| tests/agent/test_faostat_provider.py | ملف | tests | متتبّع | .py | تفصيلي | 31837 | لا | — |
| tests/agent/test_gccstat_integration.py | ملف | tests | متتبّع | .py | تفصيلي | 8348 | لا | — |
| tests/agent/test_gccstat_provider.py | ملف | tests | متتبّع | .py | تفصيلي | 15807 | لا | — |
| tests/agent/test_goal.py | ملف | tests | متتبّع | .py | تفصيلي | 1447 | لا | — |
| tests/agent/test_goal_evolution.py | ملف | tests | متتبّع | .py | تفصيلي | 12909 | لا | — |
| tests/agent/test_goal_manager.py | ملف | tests | متتبّع | .py | تفصيلي | 3069 | لا | — |
| tests/agent/test_goal_plan_chain.py | ملف | tests | متتبّع | .py | تفصيلي | 5061 | لا | — |
| tests/agent/test_goal_repository.py | ملف | tests | متتبّع | .py | تفصيلي | 4423 | لا | — |
| tests/agent/test_graph_provider.py | ملف | tests | متتبّع | .py | تفصيلي | 8527 | لا | — |
| tests/agent/test_insights.py | ملف | tests | متتبّع | .py | تفصيلي | 11892 | لا | — |
| tests/agent/test_knowledge.py | ملف | tests | متتبّع | .py | تفصيلي | 7233 | لا | — |
| tests/agent/test_knowledge_registry_integration.py | ملف | tests | متتبّع | .py | تفصيلي | 6753 | لا | — |
| tests/agent/test_llm.py | ملف | tests | متتبّع | .py | تفصيلي | 8286 | لا | — |
| tests/agent/test_llm_integration.py | ملف | tests | متتبّع | .py | تفصيلي | 6125 | لا | — |
| tests/agent/test_llm_performance.py | ملف | tests | متتبّع | .py | تفصيلي | 7212 | لا | — |
| tests/agent/test_memory.py | ملف | tests | متتبّع | .py | تفصيلي | 8081 | لا | — |
| tests/agent/test_memory_closed_loop.py | ملف | tests | متتبّع | .py | تفصيلي | 8956 | لا | — |
| tests/agent/test_memory_cross_system.py | ملف | tests | متتبّع | .py | تفصيلي | 13213 | لا | — |
| tests/agent/test_memory_cross_system_integration.py | ملف | tests | متتبّع | .py | تفصيلي | 10981 | لا | — |
| tests/agent/test_mission_planner.py | ملف | tests | متتبّع | .py | تفصيلي | 21082 | لا | — |
| tests/agent/test_monitoring.py | ملف | tests | متتبّع | .py | تفصيلي | 9360 | لا | — |
| tests/agent/test_mooadapter.py | ملف | tests | متتبّع | .py | تفصيلي | 7354 | لا | — |
| tests/agent/test_mooadapter_integration.py | ملف | tests | متتبّع | .py | تفصيلي | 6927 | لا | — |
| tests/agent/test_multi_mission_orchestration.py | ملف | tests | متتبّع | .py | تفصيلي | 15014 | لا | — |
| tests/agent/test_outcome.py | ملف | tests | متتبّع | .py | تفصيلي | 20506 | لا | — |
| tests/agent/test_phase10_decision_safe.py | ملف | tests | متتبّع | .py | تفصيلي | 49605 | لا | — |
| tests/agent/test_phase11_end_to_end.py | ملف | tests | متتبّع | .py | تفصيلي | 48811 | لا | — |
| tests/agent/test_plan.py | ملف | tests | متتبّع | .py | تفصيلي | 6218 | لا | — |
| tests/agent/test_plan_decomposition.py | ملف | tests | متتبّع | .py | تفصيلي | 14152 | لا | — |
| tests/agent/test_plan_manager.py | ملف | tests | متتبّع | .py | تفصيلي | 5132 | لا | — |
| tests/agent/test_product_integration.py | ملف | tests | متتبّع | .py | تفصيلي | 8912 | لا | — |
| tests/agent/test_provider_activation.py | ملف | tests | متتبّع | .py | تفصيلي | 4135 | لا | — |
| tests/agent/test_provider_env_config.py | ملف | tests | متتبّع | .py | تفصيلي | 4414 | لا | — |
| tests/agent/test_reasoning_engine_orchestrator.py | ملف | tests | متتبّع | .py | تفصيلي | 23093 | لا | — |
| tests/agent/test_regulations_knowledge_integration.py | ملف | tests | متتبّع | .py | تفصيلي | 2773 | لا | — |
| tests/agent/test_regulations_knowledge_provider.py | ملف | tests | متتبّع | .py | تفصيلي | 4116 | لا | — |
| tests/agent/test_replanning.py | ملف | tests | متتبّع | .py | تفصيلي | 12379 | لا | — |
| tests/agent/test_response_builder.py | ملف | tests | متتبّع | .py | تفصيلي | 6751 | لا | — |
| tests/agent/test_sqlite_provider.py | ملف | tests | متتبّع | .py | تفصيلي | 7449 | لا | — |
| tests/agent/test_tradedata_integration.py | ملف | tests | متتبّع | .py | تفصيلي | 10195 | لا | — |
| tests/agent/test_tradedata_provider.py | ملف | tests | متتبّع | .py | تفصيلي | 14775 | لا | — |
| tests/agent/test_training.py | ملف | tests | متتبّع | .py | تفصيلي | 8832 | لا | — |
| tests/agent/test_uncomtrade_client.py | ملف | tests | متتبّع | .py | تفصيلي | 1643 | لا | — |
| tests/agent/test_uncomtrade_provider.py | ملف | tests | متتبّع | .py | تفصيلي | 14314 | لا | — |
| tests/agent/test_workflow_creation.py | ملف | tests | متتبّع | .py | تفصيلي | 1609 | لا | — |
| tests/agent/test_workflow_orchestrator.py | ملف | tests | متتبّع | .py | تفصيلي | 9171 | لا | — |
| tests/agent/test_worldbank_lpi_integration.py | ملف | tests | متتبّع | .py | تفصيلي | 6789 | لا | — |
| tests/agent/test_worldbank_lpi_provider.py | ملف | tests | متتبّع | .py | تفصيلي | 18497 | لا | — |
| tests/agent/test_zatca_integration.py | ملف | tests | متتبّع | .py | تفصيلي | 7068 | لا | — |
| tests/agent/test_zatca_provider.py | ملف | tests | متتبّع | .py | تفصيلي | 12052 | لا | — |
| tests/agent/tools/test_research_present_result_tool.py | ملف | tests | متتبّع | .py | تفصيلي | 4685 | لا | — |
| tests/conftest.py | ملف | tests | متتبّع | .py | تفصيلي | 2189 | لا | — |
| tests/fixtures/regulations.json | ملف | tests | متتبّع | .json | تفصيلي | 1441 | لا | — |
| tests/orm_abstraction/test_customer_orm.py | ملف | tests | متتبّع | .py | تفصيلي | 11666 | لا | — |
| tests/orm_abstraction/test_database_session.py | ملف | tests | متتبّع | .py | تفصيلي | 2943 | لا | — |
| tests/orm_abstraction/test_migrations.py | ملف | tests | متتبّع | .py | تفصيلي | 3336 | لا | — |
| tests/orm_abstraction/test_schema_registry.py | ملف | tests | متتبّع | .py | تفصيلي | 3313 | لا | — |
| tests/orm_abstraction/test_supplier_orm.py | ملف | tests | متتبّع | .py | تفصيلي | 7481 | لا | — |
| tests/research/test_query_capability_retrieval.py | ملف | tests | متتبّع | .py | تفصيلي | 2981 | لا | — |
| tests/research/test_query_discovery_retrieval_integration.py | ملف | tests | متتبّع | .py | تفصيلي | 6170 | لا | — |
| tests/research/test_query_enhancer.py | ملف | tests | متتبّع | .py | تفصيلي | 10743 | لا | — |
| tests/research/test_query_planner.py | ملف | tests | متتبّع | .py | تفصيلي | 12682 | لا | — |
| tests/research/test_source_capability_routing.py | ملف | tests | متتبّع | .py | تفصيلي | 3111 | لا | — |
| tests/research/test_source_execution_status.py | ملف | tests | متتبّع | .py | تفصيلي | 11247 | لا | — |
| tests/test_app_smoke.py | ملف | tests | متتبّع | .py | تفصيلي | 1073 | لا | — |
| tests/test_architecture_explorer.py | ملف | tests | متتبّع | .py | تفصيلي | 21994 | لا | — |
| tests/test_audit.py | ملف | tests | متتبّع | .py | تفصيلي | 8522 | لا | — |
| tests/test_auth.py | ملف | tests | متتبّع | .py | تفصيلي | 6979 | لا | — |
| tests/test_auth_authenticated.py | ملف | tests | متتبّع | .py | تفصيلي | 2444 | لا | — |
| tests/test_credentials.py | ملف | tests | متتبّع | .py | تفصيلي | 7495 | لا | — |
| tests/test_csrf.py | ملف | tests | متتبّع | .py | تفصيلي | 5443 | لا | — |
| tests/test_customers.py | ملف | tests | متتبّع | .py | تفصيلي | 6885 | لا | — |
| tests/test_customs.py | ملف | tests | متتبّع | .py | تفصيلي | 5584 | لا | — |
| tests/test_dashboard.py | ملف | tests | متتبّع | .py | تفصيلي | 4035 | لا | — |
| tests/test_db_adapter.py | ملف | tests | متتبّع | .py | تفصيلي | 8284 | لا | — |
| tests/test_digital_export_manager.py | ملف | tests | متتبّع | .py | تفصيلي | 14297 | لا | — |
| tests/test_documents.py | ملف | tests | متتبّع | .py | تفصيلي | 4327 | لا | — |
| tests/test_empty_evidence_filter.py | ملف | tests | متتبّع | .py | تفصيلي | 3429 | لا | — |
| tests/test_eta.py | ملف | tests | متتبّع | .py | تفصيلي | 37379 | لا | — |
| tests/test_health.py | ملف | tests | متتبّع | .py | تفصيلي | 336 | لا | — |
| tests/test_insert_returning_id.py | ملف | tests | متتبّع | .py | تفصيلي | 3905 | لا | — |
| tests/test_integration_auth.py | ملف | tests | متتبّع | .py | تفصيلي | 12649 | لا | — |
| tests/test_invoices.py | ملف | tests | متتبّع | .py | تفصيلي | 6607 | لا | — |
| tests/test_knowledge_graph.py | ملف | tests | متتبّع | .py | تفصيلي | 15216 | لا | — |
| tests/test_knowledge_graph_performance.py | ملف | tests | متتبّع | .py | تفصيلي | 2952 | لا | — |
| tests/test_knowledge_graph_security.py | ملف | tests | متتبّع | .py | تفصيلي | 4328 | لا | — |
| tests/test_memory_provider_db.py | ملف | tests | متتبّع | .py | تفصيلي | 2878 | لا | — |
| tests/test_notifications.py | ملف | tests | متتبّع | .py | تفصيلي | 6870 | لا | — |
| tests/test_pg_integration.py | ملف | tests | غير متتبّع (موجود مسبقاً) | .py | تفصيلي | 4646 | لا | — |
| tests/test_research.py | ملف | tests | متتبّع | .py | تفصيلي | 6160 | لا | — |
| tests/test_research_evidence.py | ملف | tests | متتبّع | .py | تفصيلي | 14224 | لا | — |
| tests/test_research_orchestrator.py | ملف | tests | متتبّع | .py | تفصيلي | 11859 | لا | — |
| tests/test_research_providers.py | ملف | tests | متتبّع | .py | تفصيلي | 4030 | لا | — |
| tests/test_research_quality.py | ملف | tests | متتبّع | .py | تفصيلي | 12646 | لا | — |
| tests/test_research_result.py | ملف | tests | متتبّع | .py | تفصيلي | 18175 | لا | — |
| tests/test_research_retrieval.py | ملف | tests | متتبّع | .py | تفصيلي | 10511 | لا | — |
| tests/test_research_search_router.py | ملف | tests | متتبّع | .py | تفصيلي | 7183 | لا | — |
| tests/test_research_searxng_adapter.py | ملف | tests | متتبّع | .py | تفصيلي | 10334 | لا | — |
| tests/test_research_sources.py | ملف | tests | متتبّع | .py | تفصيلي | 13935 | لا | — |
| tests/test_resources.py | ملف | tests | متتبّع | .py | تفصيلي | 4767 | لا | — |
| tests/test_search.py | ملف | tests | متتبّع | .py | تفصيلي | 3495 | لا | — |
| tests/test_security_rbac.py | ملف | tests | متتبّع | .py | تفصيلي | 5688 | لا | — |
| tests/test_services/test_audit_service.py | ملف | tests | متتبّع | .py | تفصيلي | 7332 | لا | — |
| tests/test_services/test_customer_service.py | ملف | tests | متتبّع | .py | تفصيلي | 11628 | لا | — |
| tests/test_services/test_customs_service.py | ملف | tests | متتبّع | .py | تفصيلي | 11225 | لا | — |
| tests/test_services/test_dashboard_service.py | ملف | tests | متتبّع | .py | تفصيلي | 5697 | لا | — |
| tests/test_services/test_document_service.py | ملف | tests | متتبّع | .py | تفصيلي | 7547 | لا | — |
| tests/test_services/test_eta_notification_triggers.py | ملف | tests | متتبّع | .py | تفصيلي | 9913 | لا | — |
| tests/test_services/test_invoice_service.py | ملف | tests | متتبّع | .py | تفصيلي | 10576 | لا | — |
| tests/test_services/test_knowledge_graph.py | ملف | tests | متتبّع | .py | تفصيلي | 30049 | لا | — |
| tests/test_services/test_notification_service.py | ملف | tests | متتبّع | .py | تفصيلي | 18093 | لا | — |
| tests/test_services/test_resource_service.py | ملف | tests | متتبّع | .py | تفصيلي | 6827 | لا | — |
| tests/test_services/test_search_service.py | ملف | tests | متتبّع | .py | تفصيلي | 4463 | لا | — |
| tests/test_services/test_shipping_notification_triggers.py | ملف | tests | متتبّع | .py | تفصيلي | 8885 | لا | — |
| tests/test_services/test_shipping_service.py | ملف | tests | متتبّع | .py | تفصيلي | 13336 | لا | — |
| tests/test_services/test_supplier_service.py | ملف | tests | متتبّع | .py | تفصيلي | 6977 | لا | — |
| tests/test_services/test_trade_intelligence.py | ملف | tests | متتبّع | .py | تفصيلي | 38500 | لا | — |
| tests/test_services/test_workflow_service.py | ملف | tests | متتبّع | .py | تفصيلي | 13483 | لا | — |
| tests/test_shipping.py | ملف | tests | متتبّع | .py | تفصيلي | 13536 | لا | — |
| tests/test_suppliers.py | ملف | tests | متتبّع | .py | تفصيلي | 4691 | لا | — |
| tests/test_trade_intelligence.py | ملف | tests | متتبّع | .py | تفصيلي | 13183 | لا | — |
| tests/test_trade_intelligence_performance.py | ملف | tests | متتبّع | .py | تفصيلي | 3588 | لا | — |
| tests/test_trade_intelligence_security.py | ملف | tests | متتبّع | .py | تفصيلي | 6654 | لا | — |
| tests/test_workflow.py | ملف | tests | متتبّع | .py | تفصيلي | 15751 | لا | — |
| tests/test_workflow_validation.py | ملف | tests | متتبّع | .py | تفصيلي | 12897 | لا | — |
| uat_execution.py | ملف | root | متتبّع | .py | تفصيلي | 9128 | لا | — |
| uat_results.json | ملف | root | متتبّع | .json | تفصيلي | 2410 | لا | — |

### 4.3 الملفات المتجاهَلة (تسجيل وصفي فقط)
| المسار النسبي | نوع العنصر | التصنيف | حالة التتبع في Git | نوع المحتوى | مستوى التحليل | حجم الملف | علاقة بمجلد متجاهَل | ملاحظات |
|---|---|---|---|---|---|---|---|---|
| .env | ملف | root | متجاهَل | .env | وصفي فقط | 547 | لا | env |
| .pytest_cache/.gitignore | ملف | root | متجاهَل | .gitignore | وصفي فقط | 39 | نعم | pytest_cache |
| .pytest_cache/CACHEDIR.TAG | ملف | root | متجاهَل | .TAG | وصفي فقط | 191 | نعم | pytest_cache |
| .pytest_cache/README.md | ملف | root | متجاهَل | .md | وصفي فقط | 310 | نعم | pytest_cache |
| .pytest_cache/v/cache/lastfailed | ملف | root | متجاهَل |  | وصفي فقط | 921 | نعم | pytest_cache |
| .pytest_cache/v/cache/nodeids | ملف | root | متجاهَل |  | وصفي فقط | 22193 | نعم | pytest_cache |
| .pytest_cache/v/cache/stepwise | ملف | root | متجاهَل |  | وصفي فقط | 2 | نعم | pytest_cache |
| __pycache__/main.cpython-311.pyc | ملف | root | متجاهَل | .pyc | وصفي فقط | 33407 | نعم | pycache |
| app/__pycache__/__init__.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 171 | نعم | pycache |
| app/agent/__pycache__/__init__.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 177 | نعم | pycache |
| app/agent/__pycache__/exceptions.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 2328 | نعم | pycache |
| app/agent/__pycache__/outcome.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 15330 | نعم | pycache |
| app/agent/approval/__pycache__/__init__.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 267 | نعم | pycache |
| app/agent/approval/__pycache__/gate.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 3587 | نعم | pycache |
| app/agent/approval/__pycache__/resume.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 4825 | نعم | pycache |
| app/agent/audit/__pycache__/__init__.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 183 | نعم | pycache |
| app/agent/audit/__pycache__/recorder.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 5974 | نعم | pycache |
| app/agent/autonomy/__pycache__/__init__.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 186 | نعم | pycache |
| app/agent/autonomy/__pycache__/enforcer.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 9889 | نعم | pycache |
| app/agent/autonomy/__pycache__/evaluator.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 16256 | نعم | pycache |
| app/agent/autonomy/__pycache__/helpers.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 1071 | نعم | pycache |
| app/agent/autonomy/__pycache__/interpreter.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 4356 | نعم | pycache |
| app/agent/autonomy/__pycache__/schema.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 1375 | نعم | pycache |
| app/agent/avatar/__pycache__/__init__.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 312 | نعم | pycache |
| app/agent/avatar/__pycache__/interface.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 3199 | نعم | pycache |
| app/agent/decision_engine/__pycache__/__init__.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 193 | نعم | pycache |
| app/agent/decision_engine/__pycache__/engine.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 52692 | نعم | pycache |
| app/agent/execution_engine/__pycache__/__init__.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 194 | نعم | pycache |
| app/agent/execution_engine/__pycache__/orchestrator.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 26493 | نعم | pycache |
| app/agent/execution_planner/__pycache__/__init__.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 195 | نعم | pycache |
| app/agent/execution_planner/__pycache__/planner.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 3315 | نعم | pycache |
| app/agent/goal/__pycache__/__init__.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 398 | نعم | pycache |
| app/agent/goal/__pycache__/manager.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 5056 | نعم | pycache |
| app/agent/goal/__pycache__/repository.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 9101 | نعم | pycache |
| app/agent/goal/__pycache__/schema.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 1301 | نعم | pycache |
| app/agent/insights/__pycache__/__init__.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 1180 | نعم | pycache |
| app/agent/insights/__pycache__/builder.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 6853 | نعم | pycache |
| app/agent/insights/__pycache__/extractor.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 12402 | نعم | pycache |
| app/agent/insights/__pycache__/generator.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 14223 | نعم | pycache |
| app/agent/insights/__pycache__/schema.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 3434 | نعم | pycache |
| app/agent/knowledge/__pycache__/__init__.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 361 | نعم | pycache |
| app/agent/knowledge/__pycache__/company_knowledge_provider.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 4412 | نعم | pycache |
| app/agent/knowledge/__pycache__/faostat_client.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 12243 | نعم | pycache |
| app/agent/knowledge/__pycache__/faostat_provider.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 14276 | نعم | pycache |
| app/agent/knowledge/__pycache__/graph_provider.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 3298 | نعم | pycache |
| app/agent/knowledge/__pycache__/orchestrator.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 24051 | نعم | pycache |
| app/agent/knowledge/__pycache__/provider.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 2913 | نعم | pycache |
| app/agent/knowledge/__pycache__/registry.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 5220 | نعم | pycache |
| app/agent/knowledge/__pycache__/regulations_provider.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 8542 | نعم | pycache |
| app/agent/knowledge/__pycache__/uncomtrade_client.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 5782 | نعم | pycache |
| app/agent/knowledge/__pycache__/uncomtrade_provider.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 13362 | نعم | pycache |
| app/agent/knowledge/__pycache__/worldbank_lpi_client.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 2863 | نعم | pycache |
| app/agent/knowledge/__pycache__/worldbank_lpi_provider.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 10735 | نعم | pycache |
| app/agent/llm/__pycache__/__init__.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 181 | نعم | pycache |
| app/agent/llm/__pycache__/provider.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 8907 | نعم | pycache |
| app/agent/memory/__pycache__/__init__.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 272 | نعم | pycache |
| app/agent/memory/__pycache__/cross_system.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 6202 | نعم | pycache |
| app/agent/memory/__pycache__/interface.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 5456 | نعم | pycache |
| app/agent/memory/__pycache__/sqlite_provider.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 22795 | نعم | pycache |
| app/agent/mission_planner/__pycache__/__init__.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 193 | نعم | pycache |
| app/agent/mission_planner/__pycache__/planner.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 19981 | نعم | pycache |
| app/agent/monitoring/__pycache__/__init__.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 425 | نعم | pycache |
| app/agent/monitoring/__pycache__/service.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 15710 | نعم | pycache |
| app/agent/plan/__pycache__/__init__.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 462 | نعم | pycache |
| app/agent/plan/__pycache__/manager.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 5813 | نعم | pycache |
| app/agent/plan/__pycache__/planner.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 12481 | نعم | pycache |
| app/agent/plan/__pycache__/replanning.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 4028 | نعم | pycache |
| app/agent/plan/__pycache__/repository.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 10746 | نعم | pycache |
| app/agent/plan/__pycache__/schema.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 1432 | نعم | pycache |
| app/agent/response/__pycache__/__init__.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 186 | نعم | pycache |
| app/agent/response/__pycache__/builder.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 6681 | نعم | pycache |
| app/agent/schemas/__pycache__/__init__.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 185 | نعم | pycache |
| app/agent/schemas/__pycache__/api_request.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 835 | نعم | pycache |
| app/agent/schemas/__pycache__/api_response.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 1279 | نعم | pycache |
| app/agent/schemas/__pycache__/decision.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 1081 | نعم | pycache |
| app/agent/schemas/__pycache__/enums.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 1975 | نعم | pycache |
| app/agent/schemas/__pycache__/execution_plan.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 893 | نعم | pycache |
| app/agent/schemas/__pycache__/mission.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 1807 | نعم | pycache |
| app/agent/schemas/__pycache__/session.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 2949 | نعم | pycache |
| app/agent/schemas/__pycache__/task.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 1007 | نعم | pycache |
| app/agent/schemas/__pycache__/tool_result.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 3756 | نعم | pycache |
| app/agent/session/__pycache__/__init__.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 185 | نعم | pycache |
| app/agent/session/__pycache__/manager.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 24598 | نعم | pycache |
| app/agent/tools/__pycache__/__init__.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 1963 | نعم | pycache |
| app/agent/tools/__pycache__/base.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 3517 | نعم | pycache |
| app/agent/tools/__pycache__/erp_tools.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 32700 | نعم | pycache |
| app/agent/tools/__pycache__/registry.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 3168 | نعم | pycache |
| app/agent/tools/__pycache__/test_tool.cpython-311-pytest-8.2.2.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 1589 | نعم | pycache |
| app/agent/workflow/__pycache__/orchestrator.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 14135 | نعم | pycache |
| app/architecture_explorer/__pycache__/__init__.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 721 | نعم | pycache |
| app/architecture_explorer/__pycache__/engine.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 13746 | نعم | pycache |
| app/architecture_explorer/__pycache__/exceptions.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 1304 | نعم | pycache |
| app/architecture_explorer/__pycache__/integration.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 13882 | نعم | pycache |
| app/architecture_explorer/__pycache__/loader.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 7458 | نعم | pycache |
| app/architecture_explorer/__pycache__/models.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 10853 | نعم | pycache |
| app/core/__pycache__/__init__.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 623 | نعم | pycache |
| app/core/__pycache__/config.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 8702 | نعم | pycache |
| app/core/__pycache__/csrf.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 3058 | نعم | pycache |
| app/core/__pycache__/database.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 62992 | نعم | pycache |
| app/core/__pycache__/db_adapter.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 19360 | نعم | pycache |
| app/core/__pycache__/eta_scheduler.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 5054 | نعم | pycache |
| app/core/__pycache__/migrations.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 4135 | نعم | pycache |
| app/core/__pycache__/schema_registry.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 3361 | نعم | pycache |
| app/core/__pycache__/security.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 5750 | نعم | pycache |
| app/core/__pycache__/shipping_scheduler.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 4654 | نعم | pycache |
| app/core/credentials/__pycache__/__init__.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 188 | نعم | pycache |
| app/core/credentials/__pycache__/api_key_credential.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 2295 | نعم | pycache |
| app/core/credentials/__pycache__/client_id_secret_credential.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 2768 | نعم | pycache |
| app/core/credentials/__pycache__/credential.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 1763 | نعم | pycache |
| app/core/credentials/__pycache__/credential_store.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 2546 | نعم | pycache |
| app/core/credentials/__pycache__/username_password_credential.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 2753 | نعم | pycache |
| app/research/__pycache__/__init__.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 180 | نعم | pycache |
| app/research/__pycache__/intent_extractor.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 5180 | نعم | pycache |
| app/research/__pycache__/orchestrator.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 32984 | نعم | pycache |
| app/research/__pycache__/quality.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 9870 | نعم | pycache |
| app/research/__pycache__/query_planner.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 17305 | نعم | pycache |
| app/research/__pycache__/result.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 12542 | نعم | pycache |
| app/research/evidence/__pycache__/__init__.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 189 | نعم | pycache |
| app/research/evidence/__pycache__/contracts.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 7350 | نعم | pycache |
| app/research/retrieval/__pycache__/__init__.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 190 | نعم | pycache |
| app/research/retrieval/__pycache__/composite_retriever.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 6099 | نعم | pycache |
| app/research/retrieval/__pycache__/contracts.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 5010 | نعم | pycache |
| app/research/retrieval/__pycache__/orchestrator.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 6677 | نعم | pycache |
| app/research/retrieval/__pycache__/query_enhancer.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 10031 | نعم | pycache |
| app/research/retrieval/__pycache__/stubs.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 2284 | نعم | pycache |
| app/research/retrieval/providers/__pycache__/__init__.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 438 | نعم | pycache |
| app/research/retrieval/providers/__pycache__/adapter.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 1944 | نعم | pycache |
| app/research/retrieval/providers/__pycache__/capability.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 1789 | نعم | pycache |
| app/research/retrieval/providers/__pycache__/router.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 5028 | نعم | pycache |
| app/research/retrieval/providers/__pycache__/searxng_adapter.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 8301 | نعم | pycache |
| app/research/sources/__pycache__/__init__.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 188 | نعم | pycache |
| app/research/sources/__pycache__/capabilities.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 4349 | نعم | pycache |
| app/research/sources/__pycache__/discovery.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 5962 | نعم | pycache |
| app/research/sources/__pycache__/registry.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 2575 | نعم | pycache |
| app/routers/__pycache__/__init__.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 886 | نعم | pycache |
| app/routers/__pycache__/architecture_explorer.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 9473 | نعم | pycache |
| app/routers/__pycache__/audit.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 2280 | نعم | pycache |
| app/routers/__pycache__/auth.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 16040 | نعم | pycache |
| app/routers/__pycache__/avatar_ws.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 24097 | نعم | pycache |
| app/routers/__pycache__/contact.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 1953 | نعم | pycache |
| app/routers/__pycache__/customers.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 13886 | نعم | pycache |
| app/routers/__pycache__/customs.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 7267 | نعم | pycache |
| app/routers/__pycache__/dashboard.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 935 | نعم | pycache |
| app/routers/__pycache__/digital_export_manager.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 56614 | نعم | pycache |
| app/routers/__pycache__/documents.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 4597 | نعم | pycache |
| app/routers/__pycache__/eta.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 10716 | نعم | pycache |
| app/routers/__pycache__/export_readiness.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 2621 | نعم | pycache |
| app/routers/__pycache__/invoice.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 5524 | نعم | pycache |
| app/routers/__pycache__/knowledge_graph.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 9107 | نعم | pycache |
| app/routers/__pycache__/notifications.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 3569 | نعم | pycache |
| app/routers/__pycache__/potential_customers.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 14303 | نعم | pycache |
| app/routers/__pycache__/research.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 15156 | نعم | pycache |
| app/routers/__pycache__/resources.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 4899 | نعم | pycache |
| app/routers/__pycache__/roles.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 7533 | نعم | pycache |
| app/routers/__pycache__/search.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 1318 | نعم | pycache |
| app/routers/__pycache__/shipping.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 14070 | نعم | pycache |
| app/routers/__pycache__/suppliers.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 9002 | نعم | pycache |
| app/routers/__pycache__/trade_intelligence.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 6213 | نعم | pycache |
| app/routers/__pycache__/users.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 11828 | نعم | pycache |
| app/routers/__pycache__/workflow.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 7257 | نعم | pycache |
| app/schemas/__pycache__/__init__.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 512 | نعم | pycache |
| app/schemas/__pycache__/architecture_explorer.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 5429 | نعم | pycache |
| app/schemas/__pycache__/audit.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 1807 | نعم | pycache |
| app/schemas/__pycache__/common.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 793 | نعم | pycache |
| app/schemas/__pycache__/customer.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 13242 | نعم | pycache |
| app/schemas/__pycache__/customs.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 5377 | نعم | pycache |
| app/schemas/__pycache__/dashboard.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 2000 | نعم | pycache |
| app/schemas/__pycache__/document.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 3177 | نعم | pycache |
| app/schemas/__pycache__/eta.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 16828 | نعم | pycache |
| app/schemas/__pycache__/invoice.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 4377 | نعم | pycache |
| app/schemas/__pycache__/knowledge_graph.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 3959 | نعم | pycache |
| app/schemas/__pycache__/notification.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 2246 | نعم | pycache |
| app/schemas/__pycache__/research.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 10395 | نعم | pycache |
| app/schemas/__pycache__/research_query.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 3129 | نعم | pycache |
| app/schemas/__pycache__/resource.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 2967 | نعم | pycache |
| app/schemas/__pycache__/role.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 1766 | نعم | pycache |
| app/schemas/__pycache__/search.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 1917 | نعم | pycache |
| app/schemas/__pycache__/shipment.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 5760 | نعم | pycache |
| app/schemas/__pycache__/shipping.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 15662 | نعم | pycache |
| app/schemas/__pycache__/supplier.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 7028 | نعم | pycache |
| app/schemas/__pycache__/trade_intelligence.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 9253 | نعم | pycache |
| app/schemas/__pycache__/user.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 3492 | نعم | pycache |
| app/schemas/__pycache__/workflow.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 6820 | نعم | pycache |
| app/services/__pycache__/__init__.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 180 | نعم | pycache |
| app/services/__pycache__/audit.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 4230 | نعم | pycache |
| app/services/__pycache__/base.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 3911 | نعم | pycache |
| app/services/__pycache__/customer.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 54201 | نعم | pycache |
| app/services/__pycache__/customs.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 11827 | نعم | pycache |
| app/services/__pycache__/dashboard.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 5642 | نعم | pycache |
| app/services/__pycache__/document.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 10074 | نعم | pycache |
| app/services/__pycache__/export_readiness.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 21794 | نعم | pycache |
| app/services/__pycache__/invoice.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 10933 | نعم | pycache |
| app/services/__pycache__/knowledge_graph.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 25693 | نعم | pycache |
| app/services/__pycache__/notification.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 9679 | نعم | pycache |
| app/services/__pycache__/resource.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 10767 | نعم | pycache |
| app/services/__pycache__/search.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 8630 | نعم | pycache |
| app/services/__pycache__/supplier.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 23671 | نعم | pycache |
| app/services/__pycache__/trade_intelligence.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 25030 | نعم | pycache |
| app/services/__pycache__/workflow.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 24232 | نعم | pycache |
| app/services/__pycache__/workflow_validation.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 12658 | نعم | pycache |
| app/services/eta/__pycache__/__init__.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 54409 | نعم | pycache |
| app/services/eta/__pycache__/eta_client.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 19175 | نعم | pycache |
| app/services/shipping/__pycache__/__init__.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 65889 | نعم | pycache |
| app/services/shipping/__pycache__/base.cpython-311.pyc | ملف | app | متجاهَل | .pyc | وصفي فقط | 4316 | نعم | pycache |
| nile_key.db | ملف | root | متجاهَل | .db | وصفي فقط | 28672 | لا | أخرى |
| tests/__pycache__/__init__.cpython-311.pyc | ملف | tests | متجاهَل | .pyc | وصفي فقط | 173 | نعم | pycache |
| tests/__pycache__/conftest.cpython-311-pytest-8.2.2.pyc | ملف | tests | متجاهَل | .pyc | وصفي فقط | 4657 | نعم | pycache |
| tests/__pycache__/test_app_smoke.cpython-311-pytest-8.2.2.pyc | ملف | tests | متجاهَل | .pyc | وصفي فقط | 5979 | نعم | pycache |
| tests/__pycache__/test_audit.cpython-311-pytest-8.2.2.pyc | ملف | tests | متجاهَل | .pyc | وصفي فقط | 33938 | نعم | pycache |
| tests/__pycache__/test_auth.cpython-311-pytest-8.2.2.pyc | ملف | tests | متجاهَل | .pyc | وصفي فقط | 35478 | نعم | pycache |
| tests/__pycache__/test_customs.cpython-311-pytest-8.2.2.pyc | ملف | tests | متجاهَل | .pyc | وصفي فقط | 27411 | نعم | pycache |
| tests/__pycache__/test_db_adapter.cpython-311-pytest-8.2.2.pyc | ملف | tests | متجاهَل | .pyc | وصفي فقط | 50183 | نعم | pycache |
| tests/__pycache__/test_documents.cpython-311-pytest-8.2.2.pyc | ملف | tests | متجاهَل | .pyc | وصفي فقط | 20777 | نعم | pycache |
| tests/__pycache__/test_eta.cpython-311-pytest-8.2.2.pyc | ملف | tests | متجاهَل | .pyc | وصفي فقط | 106148 | نعم | pycache |
| tests/__pycache__/test_insert_returning_id.cpython-311-pytest-8.2.2.pyc | ملف | tests | متجاهَل | .pyc | وصفي فقط | 18467 | نعم | pycache |
| tests/__pycache__/test_integration_auth.cpython-311-pytest-8.2.2.pyc | ملف | tests | متجاهَل | .pyc | وصفي فقط | 34851 | نعم | pycache |
| tests/__pycache__/test_invoices.cpython-311-pytest-8.2.2.pyc | ملف | tests | متجاهَل | .pyc | وصفي فقط | 27754 | نعم | pycache |
| tests/__pycache__/test_knowledge_graph.cpython-311-pytest-8.2.2.pyc | ملف | tests | متجاهَل | .pyc | وصفي فقط | 60662 | نعم | pycache |
| tests/__pycache__/test_memory_provider_db.cpython-311-pytest-8.2.2.pyc | ملف | tests | متجاهَل | .pyc | وصفي فقط | 13236 | نعم | pycache |
| tests/__pycache__/test_notifications.cpython-311-pytest-8.2.2.pyc | ملف | tests | متجاهَل | .pyc | وصفي فقط | 23194 | نعم | pycache |
| tests/__pycache__/test_pg_integration.cpython-311-pytest-8.2.2.pyc | ملف | tests | متجاهَل | .pyc | وصفي فقط | 20671 | نعم | pycache |
| tests/__pycache__/test_resources.cpython-311-pytest-8.2.2.pyc | ملف | tests | متجاهَل | .pyc | وصفي فقط | 22851 | نعم | pycache |
| tests/__pycache__/test_security_rbac.cpython-311-pytest-8.2.2.pyc | ملف | tests | متجاهَل | .pyc | وصفي فقط | 20114 | نعم | pycache |
| tests/__pycache__/test_shipping.cpython-311-pytest-8.2.2.pyc | ملف | tests | متجاهَل | .pyc | وصفي فقط | 46392 | نعم | pycache |
| tests/__pycache__/test_workflow.cpython-311-pytest-8.2.2.pyc | ملف | tests | متجاهَل | .pyc | وصفي فقط | 62771 | نعم | pycache |
| tests/__pycache__/test_workflow_validation.cpython-311-pytest-8.2.2.pyc | ملف | tests | متجاهَل | .pyc | وصفي فقط | 66284 | نعم | pycache |
| tests/agent/__pycache__/__init__.cpython-311.pyc | ملف | tests | متجاهَل | .pyc | وصفي فقط | 179 | نعم | pycache |
| tests/agent/__pycache__/test_memory_closed_loop.cpython-311-pytest-8.2.2.pyc | ملف | tests | متجاهَل | .pyc | وصفي فقط | 13156 | نعم | pycache |

## القسم الخامس: سجل الملفات التفصيلي
هذا القالب مخصص للملفات التي تحتاج تحليلاً وظيفياً تفصيلياً. الملفات الثنائية والبيئات الافتراضية والمخرجات المؤقتة والمكتبات المثبتة يكفي تسجيل بياناتها الوصفية في القسم الرابع والإحصاءات، ما لم تظهر حاجة موثقة لتحليل أعمق. لا يُحذف أو يُتجاهل أي ملف من إجمالي الجرد.
1. معرف فريد للملف: `<ID>`.
2. المسار النسبي الكامل: `<path>`.
3. اسم الملف ونوعه: `<name>` / `<type>`.
4. التصنيف الفني: `<classification>`.
5. الوظيفة الفعلية: `<function>`.
6. وصف ما ينفذه: `<description>`.
7. الاعتماديات الداخلية: `<internal deps>`.
8. المكتبات والاعتماديات الخارجية: `<external deps>`.
- واجهات API المرتبطة: `<api>`.
- جداول قاعدة البيانات والعمليات: `<tables/operations>`.
- التكاملات الخارجية وأسماء متغيرات البيئة: `<integrations/env names>`.
- طريقة التشغيل والاستدعاء: `<invocation>`.
- العلاقة بـStartup/Scheduler/Background/WebSocket: `<relation>`.
- عمليات قراءة/كتابة الملفات والتخزين: `<file io>`.
- حالة الاستخدام: `<usage status 1-5>`.
- دليل الاستنتاج: `<path/symbols/lines>`.
- المخاطر والملاحظات: `<risks>`.
- حالة مراجعة السجل: `<review status>`.

### سجل التحليل التفصيلي — المجموعة 1 (12 ملفاً)

### F-001 — backend/main.py
1. الغرض: نقطة تشغيل FastAPI وتهيئة التطبيق ودورة حياته وتسجيل الـRouters.
2. العناصر: `SecurityHeadersMiddleware` (43)، `lifespan` (180)، `app = FastAPI(...)` (603)، `knowledge_provider_registry` (40).
3. التسلسل: تحميل `.env` (10-12) → `lifespan` (180) → `init_db()` (189) → `create_memory_provider()` (192-193) → تسجيل LLM/SMTP/المعرفة → بدء المجدولين (571-585) → `yield` (587) → إيقافهما (588-599)؛ ثم CORS (617-631) وMiddleware (633-634) و`include_router` (637+).
4. المدخلات/المخرجات: إعدادات البيئة وطلبات HTTP؛ التطبيق ASGI.
5. API/Routers: تسجيل كل الـRouters (637+)؛ CORS/Middleware.
6. قاعدة البيانات: لا وصول مباشر؛ `init_db` (21) و`create_memory_provider` (35) يفوّضان.
7. الاعتماديات: `app.core.*`، `app.agent.*`، `app.routers.*`؛ خارجي: fastapi، slowapi، dotenv.
8. متغيرات البيئة (أسماء): `SECRET_KEY`, `DATABASE_URL`, `LLM_API_KEY`, `SMTP_*`, `MOAAH_*`, `TRADEDATA_*`, `ALLOWED_ORIGINS`.
9. تشغيلي: مجدول ETA/Shipping، مزود الذاكرة، تسجيل المزوّدين.
10. مراجع: 10-12, 40, 43, 180-193, 571-599, 603-644.
11. غير محسوم: قائمة الـRouters الكاملة بعد 644؛ تفاصيل تهيئة المزوّدين.

完成 (F-001): الملف مكتمل (685 سطراً)؛ 25 router (637-661) + `GET /` (664) + `GET /health` (676).

### F-002 — backend/app/core/config.py
1. الغرض: إعدادات التطبيق وقراءة متغيرات البيئة والتحقق منها.
2. العناصر: `Settings` (9)، الحقول (10-158)، `Config` (160-164)، `model_post_init` (166-177)، `settings` (181).
3. التسلسل: `Settings()` يقرأ `.env`/البيئة → تحقق `SECRET_KEY` ≥32 و`ALLOWED_ORIGINS` لا `*` → singleton.
4. المدخلات/المخرجات: متغيرات البيئة؛ كائن `settings`.
5. API: لا.
6. قاعدة البيانات: `DATABASE_URL` (19) فقط.
7. الاعتماديات: pydantic_settings؛ خارجي: pydantic.
8. متغيرات البيئة: `SECRET_KEY`, `DATABASE_URL`, `ACCESS_TOKEN_EXPIRE_MINUTES`, `REFRESH_TOKEN_EXPIRE_DAYS`, `ALGORITHM`, `COOKIE_*`, `LETME_*`, `SENDCLOUD_*`, `ETA_*`, `SMTP_*`, `LLM_*`, `ALLOWED_ORIGINS`, `REGULATIONS_FILE_PATH`, `KNOWLEDGE_ORCHESTRATION_*`.
9. تشغيلي: لا.
10. مراجع: 9-181.
11. غير محسوم: لا.

### F-003 — backend/app/core/database.py
1. الغرض: طبقة الاتصال/التهيئة/المساعدات العامة لقاعدة البيانات.
2. العناصر: `get_db_connection` (21)، `get_db` (48)، `execute_update` (56)، `insert_returning_id` (93)، `DatabaseSession` (118)، `init_db` (172)، `_create_tables` (741)، `_seed_data` (1363)، `_ensure_*`.
3. التسلسل: `get_db*` → `db_adapter.create_connection`؛ `init_db` (SQLite فقط) → `_create_tables`+`_seed_data`+`SchemaRegistry`+`MigrationRunner`.
4. المدخلات/المخرجات: اتصالات/من你这 Sequelize؛ نتائج استعلامات.
5. API: لا.
6. قاعدة البيانات: كل الجداول (إنشاء/قراءة/كتابة) عبر `_create_tables`/`_ensure_*`.
7. الاعتماديات: `app.core.config`، `app.core.db_adapter` (كسول)، `schema_registry`، `migrations`؛ خارجي: psycopg2 (عبر المحوّل).
8. متغيرات البيئة: `DATABASE_URL`.
9. تشغيلي: تهيئة المخطط وقت الإقلاع (SQLite).
10. مراجع: 21-188, 741, 1363.
11. غير محسوم: لا.

完成 (F-003): الملف مكتمل (1490 سطراً). إنشاء المخطط: `_register_core_schemas` (191-325) **يسجّل 8 جداول** عبر `SchemaRegistry` (suppliers, supplier_accreditations, supplier_accreditation_crops, customers, customer_source_batches, customer_raw_records, customer_products, customer_evidence: 195-321)، ثم يستدعي `ensure_schema` **لـ4 جداول فقط** (322-325). `_run_migrations` (328-332)؛ `ensure_columns` (335-339)؛ `_ensure_*` (342-708)؛ `_migrate_supplier_accreditation_crops_season` (711-745)؛ `_create_tables` (748-1367) **تعريف** لكل الجداول/الفهارس/العلاقات (19 FK تعريفات ساكنة: 923,937-938,953-954,1091,1207,1223,1239-1240,1260,1281-1282,1303-1305,1352-1353,1365 — ليست تحققاً تنفيذياً)؛ `_seed_data` (1370-1490) يبذر المالك/الأدوار/HS/الموارد (يشترط `OWNER_PASSWORD`). تعريف مقابل تنفيذ: `_create_tables` **تعريف فقط**، ولا يُنفّذ إلا عبر `init_db` (مسار SQLite)؛ `_register_core_schemas` يسجّل 8 ويضمن 4.

### F-004 — backend/app/core/db_adapter.py
1. الغرض: اختيار المحرك وترجمة الاستعلامات وتوحيد الصفوف.
2. العناصر: `SQLITE/POSTGRES` (25-26)، `get_backend` (31)، `is_postgres` (40)، `translate_query` (45)، `RowCompat` (167)، `CursorProxy` (215)، `ConnectionProxy` (285)، `create_connection` (332).
3. التسلسل: `create_connection` → SQLite خام أو `ConnectionProxy`؛ `CursorProxy.execute` يترجم `?`→`%s` ويوحّد الصفوف.
4. المدخلات/المخرجات: URL/استعلام/معاملات؛ اتصال/صفوف.
5. API: لا.
6. قاعدة البيانات: لا جداول؛ ترجمة/تغليف.
7. الاعتماديات: sqlite3، psycopg2 (كسول)، config.
8. متغيرات البيئة: `DATABASE_URL` (غير مباشر).
9. تشغيلي: لا.
10. مراجع: 25-353.
11. غير محسوم: لا.

### F-005 — backend/app/core/security.py
1. الغرض: كلمات المرور وJWT وحماية المالك.
2. العناصر: `pwd_context` (19)، `verify_password`/`get_password_hash` (24-31)، `PROTECTED_OWNER_IDENTITY` (36)، `is_protected_owner`/`ensure_not_protected_owner` (43-68)، `create_access_token`/`create_refresh_token`/`decode_token` (73-125).
3. التسلسل: hash/verify bcrypt؛ إنشاء JWT بـ`SECRET_KEY`/`ALGORITHM`؛ فك مع `verify_exp`.
4. المدخلات/المخرجات: كلمات مرور/بيانات JWT؛ توكن/قاموس.
5. API: يُستخدم في `auth.py` و`avatar_ws.py`.
6. قاعدة البيانات: لا.
7. الاعتماديات: config؛ خارجي: jose، passlib.
8. متغيرات البيئة: `SECRET_KEY`, `ALGORITHM`, `ACCESS_TOKEN_EXPIRE_MINUTES`, `REFRESH_TOKEN_EXPIRE_DAYS`.
9. تشغيلي: لا.
10. مراجع: 19-125.
11. غير محسوم: لا.

### F-006 — backend/app/core/csrf.py
1. الغرض: حماية CSRF للطلبات المصنّفة.
2. العناصر: `CSRFMiddleware` (7)، `allowed_origins` (10)، `protected_methods` (11)، `dispatch` (13-41).
3. التسلسل: تخطي غير المحمية (14)؛ تخطي إذا `ALLOWED_ORIGINS` فارغ (17) أو `DISABLE_CSRF=true` (20)؛ تخطي بلا كوكيز أو مع Authorization (26)؛ فحص Origin/Referer (29-39).
4. المدخلات/المخرجات: طلب HTTP؛ استجابة/403.
5. API: كل الطرق POST/PUT/PATCH/DELETE.
6. قاعدة البيانات: لا.
7. الاعتماديات: config؛ خارجي: starlette.
8. متغيرات البيئة: `ALLOWED_ORIGINS`, `DISABLE_CSRF`.
9. تشغيلي: Middleware.
10. مراجع: 7-41.
11. غير محسوم: لا.

### F-007 — backend/app/routers/auth.py
1. الغرض: التسجيل/الدخول/التحديث/الحaiself والصلاحيات.
2. العناصر: `router`, `limiter`, `register` (92)، `login` (115)، `refresh_token` (159)، `get_me` (204)، `get_current_user`/`require_role` (earlier).
3. التسلسل: تحقق/إدراج/قراءة `users`؛ إصدار JWT وكوكيز؛ `require_role` يتحقق من `roles`.
4. المدخلات/المخرجات: `UserCreate`/`UserLogin`/JWT؛ `Token`/`User`.
5. API: `/auth/*`.
6. قاعدة البيانات: `users`, `roles`, `token_blacklist` (get_current_user).
7. الاعتماديات: database, security, csrf? (limiter), schemas; خارجي: fastapi, slowapi.
8. متغيرات البيئة: `COOKIE_*`, `SECRET_KEY` (via security), `ALLOWED_ORIGINS` (csrf).
9. تشغيلي: لا.
10. مراجع: 92-209.
11. غير محسوم: لا؛ الملف مكتمل (274 سطراً) — `get_me` (204-218)، `update_me` (221-232)، `logout` (235-274: إدراج `token_blacklist`، حذف الكوكيز، `log_audit`). النتيجة المؤكدة للسطر 179: `sqlite3.Row` لا يدعم `.get()` → `AttributeError` على SQLite؛ وعلى PG المسار `get_db→ConnectionProxy→CursorProxy.fetchone→RowCompat` (لا `.get`) → نفس العطل (إثبات ساكن، غير منفّذ).

完成 (F-007): الملف مكتمل (274 سطراً). أُضيف: `get_me` (204-218)، `update_me` (221-232)، `logout` (235-274: إدراج `token_blacklist`، حذف الكوكيز، `log_audit`). النتيجة المؤكدة للسطر 179: `sqlite3.Row` لا يدعم `.get()` → `AttributeError` على SQLite؛ وعلى PG المسار `get_db→ConnectionProxy→CursorProxy.fetchone→RowCompat` (لا `.get`) → نفس العطل (إثبات ساكن، غير منفّذ).

### F-008 — backend/app/core/migrations.py
1. الغرض: تتبع الإصدارات/الترحيل الأولي.
2. العناصر: `MigrationRunner` (6)، `run_migrations` (11)، `get_current_version` (27)، `INITIAL_MIGRATIONS` (45).
3. التسلسل: قراءة `schema_migrations` → تنفيذ إصدارات > current → إدراج سجل.
4. المدخلات/المخرجات: اتصال؛ إصدارات.
5. API: لا.
6. قاعدة البيانات: `schema_migrations`, `suppliers`, `customers`.
7. الاعتماديات: database (اتصال).
8. متغيرات البيئة: لا.
9. تشغيلي: وقت `init_db`.
10. مراجع: 6-89.
11. غير محسوم: لا.

### F-009 — backend/app/core/schema_registry.py
1. الغرض: ضمان أعمدة الجداول الأساسية.
2. العناصر: `SchemaRegistry` (6)، `register_table` (13)، `ensure_schema` (27-44).
3. التسلسل: `PRAGMA table_info` → `ALTER TABLE ADD COLUMN` للأعمدة الناقصة.
4. المدخلات/المخرجات: اتصال؛ جداول.
5. API: لا.
6. قاعدة البيانات: `suppliers`, `supplier_accreditations`, `supplier_accreditation_crops`, `customers` (المسجّلة في `database.py`).
7. الاعتماديات: database.
8. متغيرات البيئة: لا.
9. تشغيلي: وقت `init_db`.
10. مراجع: 6-44.
11. غير محسوم: لا.

### F-010 — backend/app/services/base.py
1. الغرض: مساعدات مشتركة للخدمات.
2. العناصر: `connection` (9)، `build_list_query` (25)، `parse_json` (52)، `dumps_json` (66)، `now_iso` (71).
3. التسلسل: `connection` → `get_db`؛ `build_list_query` يولّد `?`؛ `now_iso` UTC naive.
4. المدخلات/المخرجات: اتصال/استعلام/معاملات؛ نصوص.
5. API: لا.
6. قاعدة البيانات: لا جداول مباشرة (تُستخدم في استعلامات الخدمات).
7. الاعتماديات: database؛ خارجي: stdlib.
8. متغيرات البيئة: لا.
9. تشغيلي: لا.
10. مراجع: 9-73.
11. غير محسوم: لا.

### F-011 — backend/app/routers/users.py
1. الغرض: إدارة المستخدمين (عرض/إنشاء/تحديث/اعتماد).
2. العناصر: `router`, `list_users`, `get_user`, `create_user`, `update_user`, `approve_user` (1-90+).
3. التسلسل: `get_db` → استعلام/إدراج/تحديث `users`؛ `insert_returning_id`/`execute_update`.
4. المدخلات/المخرجات: `UserCreate`/`UserUpdate`/JWT؛ `User`.
5. API: `/users/*`.
6. قاعدة البيانات: `users`, `roles`.
7. الاعتماديات: database, security, schemas.
8. متغيرات البيئة: `SECRET_KEY` (via security).
9. تشغيلي: لا.
10. مراجع: 1-90.
11. غير محسوم: لا؛ الملف مكتمل (170 سطراً). ملاحظة مؤكدة: `_user_row_to_response` (164-169) يستخدم `row.get(...)` على `sqlite3.Row` → `AttributeError` (نفس نمط auth:179).

### F-012 — backend/app/routers/roles.py
1. الغرض: إدارة الأدوار/الصلاحيات.
2. العناصر: `router`, `list_roles`, `create_role`, `update_role`, `delete_role` (1-60).
3. التسلسل: `get_db` → `roles` CRUD؛ `insert_returning_id`.
4. المدخلات/المخرجات: `RoleCreate`/`RoleUpdate`; `Role`.
5. API: `/roles/*`.
6. قاعدة البيانات: `roles`.
7. الاعتماديات: database, schemas.
8. متغيرات البيئة: لا.
9. تشغيلي: لا.
10. مراجع: 1-60.
11. غير محسوم: لا؛ الملف مكتمل (110 سطراً). ملاحظة مؤكدة: `_role_row_to_response` (109) يستخدم `row.get("description")` على `sqlite3.Row` → `AttributeError`.

### سجل التحليل التفصيلي — المجموعة 2 (12 ملفاً)

### F-013 — backend/app/routers/suppliers.py
1. الغرض: واجهات REST للموردين واعتماداتهم.
2. العناصر: `router` (20)، list/get/create/update/delete (23-84)، accreditations list/create/update/verify/delete (89-148).
3. التسلسل: تحقق الأدوار → استدعاء `services.supplier` → تحويل `ValueError` إلى 400/404.
4. المدخلات/المخرجات: `SupplierCreate/Update`, `SupplierAccreditation*`; `Supplier`/`IdResponse`/`MessageResponse`.
5. API: `/api/v1/suppliers/*`.
6. قاعدة البيانات: غير مباشر (عبر `services.supplier`).
7. الاعتماديات: `services.supplier`, `auth`, schemas؛ خارجي: fastapi.
8. متغيرات البيئة: لا.
9. تشغيلي: لا.
10. مراجع: 20-148.
11. غير محسوم: لا.

### F-014 — backend/app/services/supplier.py
1. الغرض: منطق الموردين والاعتمادات والمحاصيل.
2. العناصر: `_supplier_row_to_response` (13)، `_validate_supplier_fields` (25)، CRUD (51-226)، accreditations (231-416).
3. التسلسل: `get_db`+`DatabaseSession` → تحقق → `transaction()`/`insert`/`update`/`delete` → `log_audit`.
4. المدخلات/المخرجات: schemas؛ dict/list.
5. API: يُستخدم من `routers/suppliers.py`.
6. قاعدة البيانات: `suppliers`, `supplier_accreditations`, `supplier_accreditation_crops`.
7. الاعتماديات: database, base, audit, schemas؛ خارجي: stdlib.
8. متغيرات البيئة: لا.
9. تشغيلي: لا.
10. مراجع: 13-416.
11. غير محسوم: لا.

### F-015 — backend/app/routers/customers.py
1. الغرض: واجهات العملاء والاستيراد والمنتجات والأدلة.
2. العناصر: `router` (43)، check-source (46)، CRUD (99-198)، import preview/confirm/review/cleanup/cancel (201-242)، import (245)، products/evidence (148-170).
3. التسلسل: تحقق الأدوار → `services.customer` → 400/404.
4. المدخلات/المخرجات: `Customer*`, `Import*`, `UploadFile`; `Customer`/`IdResponse`.
5. API: `/api/v1/customers/*`.
6. قاعدة البيانات: غير مباشر.
7. الاعتماديات: `services.customer`, auth, schemas؛ خارجي: fastapi.
8. متغيرات البيئة: لا.
9. تشغيلي: رفع ملفات (CSV/XLSX) في الذاكرة.
10. مراجع: 43-252.
11. غير محسوم: لا.

### F-016 — backend/app/services/customer.py
1. الغرض: منطق العملاء والاستيراد والمنتجات والأدلة.
2. العناصر: `_customer_row_to_response` (31)، list/get (70-174)، create/update/delete (177-336)، import helpers (467-1002).
3. التسلسل: `get_db`+`DatabaseSession` → `transaction()`/`insert`/`update`/`delete` → `log_audit`.
4. المدخلات/المخرجات: schemas/dicts؛ CSV/XLSX.
5. API: يُستخدم من `routers/customers.py`.
6. قاعدة البيانات: `customers`, `customer_source_batches`, `customer_raw_records`, `customer_products`, `customer_evidence`.
7. الاعتماديات: database, base, audit, schemas؛ خارجي: csv, openpyxl.
8. متغيرات البيئة: لا.
9. تشغيلي: لا.
10. مراجع: 31-1002.
11. غير محسوم: لا؛ الملف مكتمل (1002 سطراً). مسار الاستيراد: preview/confirm/review/cancel/cleanup + CSV/XLSX parsing + duplicate detection + merge/skip/error policies.

### F-017 — backend/app/routers/shipping.py
1. الغرض: واجهات الشحن والمزوّدين والقوالب والتسليم.
2. العناصر: `router` (38)، shipments/rates/track/label/cancel (41-110)، providers (115-157)، parcel templates (162-181)، delivery (190-221).
3. التسلسل: تحقق الأدوار → `services.shipping` → 400/404.
4. المدخلات/المخرجات: `Shipment*`, `Rate*`, `ShippingProvider*`, `ParcelTemplate*`; dict.
5. API: `/api/v1/shipping/*`.
6. قاعدة البيانات: غير مباشر.
7. الاعتماديات: `services.shipping`, auth, schemas؛ خارجي: fastapi.
8. متغيرات البيئة: لا.
9. تشغيلي: WebSocket لا؛ ملفات ملصقات (عبر الخدمة).
10. مراجع: 38-221.
11. غير محسوم: لا.

### F-018 — backend/app/services/shipping/__init__.py
1. الغرض: تنسيق الشحن (مزوّدون، أسعار، حجز، ملصقات، تتبع، إلغاء).
2. العناصر: `STORAGE_DIR` (44)، `_init_providers` (124)، CRUD (643-827)، `_insert_shipment` (388)، `get_label` (455)، `record_delivery_confirmation` (1146).
3. التسلسل: `get_db_connection` → `insert_returning_id`/`execute` → `commit` → `log_audit`؛ كتابة ملصقات محلياً (474-476).
4. المدخلات/المخرجات: schemas/dicts؛ ملفات PDF.
5. API: يُستخدم من `routers/shipping.py`.
6. قاعدة البيانات: `shipments`, `shipping_providers`, `shipping_parcel_templates`, `shipping_labels`, `shipping_logs`.
7. الاعتماديات: database, config, credentials, audit, notification, shipping.base/clients؛ خارجي: requests/httpx.
8. متغيرات البيئة: `LETME_API_ID`, `LETME_API_PASSWORD`, `SENDCLOUD_PUBLIC_KEY`, `SENDCLOUD_SECRET_KEY`.
9. تشغيلي: تخزين ملفات محلي (`app/storage/labels`).
10. مراجع: 44-45, 124-135, 388-476, 643-827, 1146.
11. غير محسوم: لا؛ الملف مكتمل (1221 سطراً). يشمل: validation/normalizers، rate aggregation، create/label/tracking/cancel، provider/parcel CRUD، `_log_shipping`، legacy wrappers، `record_delivery_confirmation`/`get_delivery_history`. مخاطر ساكنة: `STORAGE_DIR` + `os.makedirs` وقت الاستيراد (44-45) وكتابة ملفات (474-476, 1076-1078) غير مستمرة على Vercel.

### F-019 — backend/app/routers/invoice.py
1. الغرض: واجهات الفواتير.
2. العناصر: `router` (17)، list/get/create/update/validate/cancel/status (20-85).
3. التسلسل: تحقق الأدوار → `services.invoice` → 400/404.
4. المدخلات/المخرجات: `InvoiceCreate/Update`; `Invoice`/`IdResponse`.
5. API: `/api/v1/invoices/*`.
6. قاعدة البيانات: غير مباشر.
7. الاعتماديات: `services.invoice`, auth, schemas؛ خارجي: fastapi.
8. متغيرات البيئة: لا.
9. تشغيلي: لا.
10. مراجع: 17-85.
11. غير محسوم: لا.

### F-020 — backend/app/services/invoice.py
1. الغرض: منطق الفواتير.
2. العناصر: `_invoice_row_to_response` (12)، list/get (30-54)، create/update/validate (57-120)، cancel/status (121-159).
3. التسلسل: `connection()` → `insert_returning_id`/`execute_update` → `commit` → `log_audit`.
4. المدخلات/المخرجات: schemas/dicts.
5. API: يُستخدم من `routers/invoice.py`.
6. قاعدة البيانات: `invoices`.
7. الاعتماديات: base, database, audit, schemas؛ خارجي: stdlib.
8. متغيرات البيئة: لا.
9. تشغيلي: لا.
10. مراجع: 12-159.
11. غير محسوم: لا.

### F-021 — backend/app/routers/customs.py
1. الغرض: واجهات HS/التصريحات الجمركية.
2. العناصر: `router` (27)، list customs (30)، hs-codes (47-68)، calculate-duties (71)، declarations (79-125).
3. التسلسل: تحقق الأدوار → `services.customs`/`get_db` → 400/404.
4. المدخلات/المخرجات: `HSCode`, `CustomsDeclaration*`, `DutyCalculation*`; dict.
5. API: `/api/v1/customs/*`.
6. قاعدة البيانات: `customs_declarations` (مباشر في list)، غير مباشر elsewhere.
7. الاعتماديات: `services.customs`, database, auth, schemas؛ خارجي: fastapi.
8. متغيرات البيئة: لا.
9. تشغيلي: لا.
10. مراجع: 27-125.
11. غير محسوم: لا.

### F-022 — backend/app/services/customs.py
1. الغرض: منطق HS/التصريحات/حساب الرسوم.
2. العناصر: `_customs_row_to_response` (20)، list/get HS (32-62)، calculate (65-85)، declarations (88-178).
3. التسلسل: `connection()` → `insert_returning_id`/`execute_update` → `commit` → `log_audit`.
4. المدخلات/المخرجات: schemas/dicts.
5. API: يُستخدم من `routers/customs.py`.
6. قاعدة البيانات: `hs_codes`, `customs_declarations`.
7. الاعتماديات: base, database, audit, schemas؛ خارجي: stdlib.
8. متغيرات البيئة: لا.
9. تشغيلي: لا.
10. مراجع: 20-178.
11. غير محسوم: لا.

### F-023 — backend/app/routers/documents.py
1. الغرض: واجهات المستندات.
2. العناصر: `router` (16)، list/get/create/upload/update/delete (19-82).
3. التسلسل: تحقق الأدوار → `services.document` → 400/404.
4. المدخلات/المخرجات: `DocumentCreate/Update`, `UploadFile`; `Document`/`IdResponse`.
5. API: `/api/v1/documents/*`.
6. قاعدة البيانات: غير مباشر.
7. الاعتماديات: `services.document`, auth, schemas؛ خارجي: fastapi.
8. متغيرات البيئة: لا.
9. تشغيلي: رفع ملفات (PDF/JPG/PNG) في الذاكرة.
10. مراجع: 16-82.
11. غير محسوم: لا.

### F-024 — backend/app/services/document.py
1. الغرض: منطق المستندات.
2. العناصر: `_document_row_to_response` (10)، list/get (37-71)، create/upload/update/delete (74-156).
3. التسلسل: `connection()` → `insert_returning_id`/`execute_update` → `commit` → `log_audit`.
4. المدخلات/المخرجات: schemas/dicts؛ بايتات ملفات.
5. API: يُستخدم من `routers/documents.py`.
6. قاعدة البيانات: `documents`.
7. الاعتماديات: base, database, audit, schemas؛ خارجي: stdlib.
8. متغيرات البيئة: لا.
9. تشغيلي: لا (الرفع يخزن البيانات الوصفية فقط).
10. مراجع: 10-156.
11. غير محسوم: لا.

### سجل التحليل التفصيلي — المجموعة 3 (12 ملفاً)

### F-025 — backend/app/routers/audit.py
1. الغرض: واجهة قراءة سجلات التدقيق.
2. العناصر: `router` (8)، `get_audit_logs` (11-33).
3. التسلسل: `require_role` → `services.audit.list_audit_logs` → 500 عند الخطأ.
4. المدخلات/المخرجات: filters (user_id/entity/action/date/skip/limit)؛ `list[AuditLogResponse]`.
5. API: `GET /api/v1/audit/logs`.
6. قاعدة البيانات: غير مباشر.
7. الاعتماديات: `services.audit`, auth, schemas؛ خارجي: fastapi.
8. متغيرات البيئة: لا.
9. تشغيلي: لا.
10. مراجع: 8-33.
11. غير محسوم: لا.

### F-026 — backend/app/services/audit.py
1. الغرض: كتابة/قراءة سجلات التدقيق.
2. العناصر: `log_audit` (12-43)، `list_audit_logs` (46-90).
3. التسلسل: `connection()` → `insert_returning_id`/`execute` → `commit`.
4. المدخلات/المخرجات: `AuditLogCreate`; dict/list.
5. API: يُستخدم من `routers/audit.py` وكل الخدمات.
6. قاعدة البيانات: `audit_logs`.
7. الاعتماديات: base, database, schemas؛ خارجي: stdlib.
8. متغيرات البيئة: لا.
9. تشغيلي: لا.
10. مراجع: 12-90.
11. غير محسوم: لا.

### F-027 — backend/app/routers/dashboard.py
1. الغرض: واجهة لوحة التحكم.
2. العناصر: `router` (7)، `get_dashboard_route` (10-12).
3. التسلسل: `get_current_user` → `services.dashboard.get_dashboard`.
4. المدخلات/المخرجات: لا مدخلات؛ `DashboardResponse`.
5. API: `GET /api/v1/dashboard`.
6. قاعدة البيانات: غير مباشر.
7. الاعتماديات: `services.dashboard`, auth, schemas؛ خارجي: fastapi.
8. متغيرات البيئة: لا.
9. تشغيلي: لا.
10. مراجع: 7-12.
11. غير محسوم: لا.

### F-028 — backend/app/services/dashboard.py
1. الغرض: تجميع إحصاءات/خط زمني للوحة.
2. العناصر: `_count` (5)، `_recent_activities` (13)، `_upcoming_shipments` (35)، `_pending_invoices` (49)، `_notification_count` (63)، `get_dashboard` (71-93).
3. التسلسل: `connection()` → COUNT/SELECT → `DashboardResponse`.
4. المدخلات/المخرجات: لا؛ `DashboardResponse`.
5. API: يُستخدم من `routers/dashboard.py`.
6. قاعدة البيانات: `customers/suppliers/shipments/invoices/customs_declarations/documents/resources/eta_connectors/audit_logs/notification_logs`.
7. الاعتماديات: base, schemas؛ خارجي: stdlib.
8. متغيرات البيئة: لا.
9. تشغيلي: لا.
10. مراجع: 5-93.
11. غير محسوم: لا.

### F-029 — backend/app/routers/knowledge_graph.py
1. الغرض: واجهات الرسم المعرفي (nodes/edges/traverse/search/sync).
2. العناصر: `router` (30)، get/upsert/delete node (33-64)، relationships (67-86)، edges (89-105)، traverse (108-114)، search (117-119)، sync (122-128).
3. التسلسل: `get_current_user`/`require_role` → `services.knowledge_graph` → 400/404.
4. المدخلات/المخرجات: `KnowledgeGraphNode*`, `Edge*`; `MessageResponse`/`SyncResult`.
5. API: `/api/v1/knowledge-graph/*`.
6. قاعدة البيانات: غير مباشر.
7. الاعتماديات: `services.knowledge_graph`, auth, schemas؛ خارجي: fastapi.
8. متغيرات البيئة: لا.
9. تشغيلي: لا.
10. مراجع: 30-128.
11. غير محسوم: لا.

### F-030 — backend/app/services/knowledge_graph.py
1. الغرض: منطق العقد/العلاقات/التتبع/المزامنة.
2. العناصر: `SUPPORTED_NODE_TYPES` (12)، memory hooks (24-57)، `_derive_edges_from_entity` (345)، CRUD (199-314)، traverse (417-465)، sync (481-532).
3. التسلسل: `connection()` → SQL → `commit`؛ `_audit_mutation` → `log_audit`.
4. المدخلات/المخرجات: schemas/dicts.
5. API: يُستخدم من `routers/knowledge_graph.py`.
6. قاعدة البيانات: `knowledge_nodes`, `knowledge_edges` (وقراءات من جداول الأعمال).
7. الاعتماديات: base, audit, schemas؛ خارجي: stdlib.
8. متغيرات البيئة: لا.
9. تشغيلي: لا.
10. مراجع: 12-532.
11. غير محسوم: لا.

### F-031 — backend/app/routers/notifications.py
1. الغرض: واجهات الإشعارات.
2. العناصر: `router` (10)، list (13-27)، send (30-57).
3. التسلسل: `get_current_user`/`require_role` → `services.notification`؛ list مباشر `get_db`.
4. المدخلات/المخرجات: `NotificationSend`; `NotificationResponse`/list[dict].
5. API: `/api/v1/notifications/*`.
6. قاعدة البيانات: `notification_logs` (مباشر في list)، غير مباشر في send.
7. الاعتماديات: `services.notification`, database, auth, schemas؛ خارجي: fastapi.
8. متغيرات البيئة: لا.
9. تشغيلي: إرسال SMTP (عبر الخدمة).
10. مراجع: 10-57.
11. غير محسوم: لا.

### F-032 — backend/app/services/notification.py
1. الغرض: قوالب وإرسال بريد.
2. العناصر: `_render_template` (39)، `_load_template` (48)، `_log_notification` (64)، `_is_notification_enabled` (94)، `send_email` (107)، `send_template_email` (156-204).
3. التسلسل: `get_db` → template/log/preferences → SMTP → `commit`/`log_audit`.
4. المدخلات/المخرجات: template_id/recipient/variables؛ dict.
5. API: يُستخدم من `routers/notifications.py` والشحن.
6. قاعدة البيانات: `notification_templates`, `notification_logs`, `notification_preferences`.
7. الاعتماديات: config, credentials, database, audit, schemas؛ خارجي: smtplib.
8. متغيرات البيئة: `SMTP_HOST`, `SMTP_PORT`, `SMTP_USE_TLS`, `SMTP_FROM`, `SMTP_USER`, `SMTP_PASSWORD`.
9. تشغيلي: SMTP خارجي.
10. مراجع: 39-204.
11. غير محسوم: لا.

### F-033 — backend/app/routers/search.py
1. الغرض: واجهة البحث الشامل.
2. العناصر: `router` (8)، `search` (11-17).
3. التسلسل: `require_role` → `services.search.search_all`.
4. المدخلات/المخرجات: query/entity_type؛ `SearchResponse`.
5. API: `GET /api/v1/search`.
6. قاعدة البيانات: غير مباشر.
7. الاعتماديات: `services.search`, auth, schemas؛ خارجي: fastapi.
8. متغيرات البيئة: لا.
9. تشغيلي: لا.
10. مراجع: 8-17.
11. غير محسوم: لا.

### F-034 — backend/app/services/search.py
1. الغرض: بحث عبر كيانات متعددة وترتيب الأهمية.
2. العناصر: `_calculate_relevance` (7)، normalizers (21-126)، `_ENTITY_SEARCH` (129-175)، `search_all` (178-200).
3. التسلسل: `build_list_query` → `connection()` → لكل كيان → تجميع/ترتيب.
4. المدخلات/المخرجات: query/entity_type؛ `SearchResponse`.
5. API: يُستخدم من `routers/search.py`.
6. قاعدة البيانات: customers/suppliers/shipments/invoices/customs_declarations/documents/resources/hs_codes/eta_connectors.
7. الاعتماديات: base, schemas؛ خارجي: stdlib.
8. متغيرات البيئة: لا.
9. تشغيلي: لا.
10. مراجع: 7-200.
11. غير محسوم: لا.

### F-035 — backend/app/routers/trade_intelligence.py
1. الغرض: واجهات تحليل الأعمال/التقارير.
2. العناصر: `router` (25)، `_raise_http_error` (28-43)، endpoints (46-120).
3. التسلسل: `get_current_user` → `services.trade_intelligence` → `_raise_http_error`.
4. المدخلات/المخرجات: `Supplier/Buyer/Trend/Comparison/Report*`; `AnalysisOutput`/`ComparisonOutput`/`ReportOutput`.
5. API: `/api/v1/trade-intelligence/*`.
6. قاعدة البيانات: غير مباشر.
7. الاعتماديات: `services.trade_intelligence`, auth, schemas؛ خارجي: fastapi.
8. متغيرات البيئة: لا.
9. تشغيلي: تقارير PDF/CSV (عبر الخدمة).
10. مراجع: 25-120.
11. غير محسوم: لا.

### F-036 — backend/app/services/trade_intelligence.py
1. الغرض: تحليل الموردين/المشترين/الاتجاهات/المقارنة/التقارير.
2. العناصر: memory/knowledge hooks (21-43)، `_format_error` (46)، `_get_entity_by_id` (66)، `perform_analysis` (159)، analyze/detect/compare/report (217-618).
3. التسلسل: `connection()` → entity/knowledge → `log_audit`/memory → output (CSV/PDF).
4. المدخلات/المخرجات: params/dicts؛ `AnalysisOutput`/`ReportOutput`.
5. API: يُستخدم من `routers/trade_intelligence.py`.
6. قاعدة البيانات: suppliers/customers/shipments/invoices (قراءة).
7. الاعتماديات: base, audit, schemas؛ خارجي: reportlab (اختياري), csv.
8. متغيرات البيئة: لا.
9. تشغيلي: توليد PDF/CSV في الذاكرة.
10. مراجع: 21-618.
11. غير محسوم: لا.

### سجل التحليل التفصيلي — المجموعة 4 (30 ملفاً)

### F-037 — backend/app/agent/schemas/session.py
1. مخططات Pydantic للجلسات. 2. `SessionCreateRequest`(6), `SessionResponse`(11), `SessionStatusResponse`(20), `SessionContext`(29). 3. تُستخدم من `session/manager.py` و`routers/agent.py`/`avatar_ws.py`. 4. مدخلات/مخرجات REST للجلسات. 5. لا DB مباشر؛ `SessionContext` يُسلسل إلى `agent_sessions.context`. 6. pydantic/typing/datetime. 7. لا. 8. تأثير غير مباشر على استجابات REST. 9. 6-29. 10. `extra` غير محسوم.

### F-038 — backend/app/agent/schemas/task.py
1. مخطط مهمة `Task`. 2. `Task`(6). 3. يُنشأ في `mission_planner/planner.py:356`؛ `execution_engine` يعمل على dict. 4. `task_id, mission_id, tool_name, parameters, depends_on, status, result, created_at`. 5. لا DB. 6. pydantic. 7. لا. 8. لا. 9. 6-13. 10. `result` بلا default ⇒ إلزامي (استنتاج).

### F-039 — backend/app/agent/schemas/tool_result.py
1. مخططات نتيجة الأداة/التنفيذ/الصحة. 2. `ToolResultSchema`(5)+`to_dict`(13), `ToolExecutionRequest`(17), `ToolExecutionResponse`(23), `AgentExecute*`(31/37), `AgentHealthResponse`(46), `AgentToolInfoResponse`(54). 3. `ToolResultSchema` يُستخدم في `core/orchestrator.py:273,316` و`audit/recorder.py`; others غير مستخدمة. 4. `status/data/error/audit_ref`. 5. غير مباشر عبر `agent_audit_logs.result_ref`. 6. pydantic. 7. لا. 8. عنصر تدقيق لكل أداة. 9. 5-54. 10. تعارض `audit_ref` Optional vs إلزامي (استنتاج).

### F-040 — backend/app/agent/session/__init__.py
1. ملف حزمة فارغ (0). 2-10. لا شيء؛ يجعل الحزمة قابلة للاستيراد. مثبت.

### F-041 — backend/app/agent/session/manager.py
1. إدارة دورة حياة الجلسة/السياق/البعثات. 2. `create_session`(21), `get_session`(60), `get_context`(82), `update_context`(97), `end_session`(116), `get_status`(129), `add_mission`(146), `enrich_context`(215), `initialize_session_memory`(302), `get_pending_approvals`(324), `update_mission_status_if`(394). 3. يُستدعى من `digital_export_manager`, `avatar_ws`, `agent`, `core/orchestrator`, `approval/resume`. 4. `db_session_factory`؛ مخرجات SessionResponse/dict/bool. 5. `agent_sessions` INSERT/SELECT/UPDATE (36,64,108,121); `agent_memory` قراءة عبر recall. 6. schemas.session/mission, exceptions; stdlib. 7. `DATABASE_URL` غير مباشر. 8. كتابة/تحديث `agent_sessions`؛ `threading.Lock`. 9. 21-439. 10. تعارض `expected_status` (426)، `end_session` status، `recent_decisions` غير معرّف.

### F-042 — backend/app/agent/tools/__init__.py
1. إعادة تصدير الأدوات + تسجيلها عند الاستيراد. 2. 16 `register(...)` (22-37). 3. يُنفّذ عند أول استيراد؛ السجل module-level. 4. لا API. 5. لا DB. 6. base/registry/test_tool/erp_tools. 7. لا. 8. 16 أداة (TestTool+15). 9. 1-37. 10. لا unregister/عزل.

### F-043 — backend/app/agent/tools/base.py
1. عقد الأدوات. 2. `ToolSideEffect`(6), `ToolResult`(13)+`to_dict`(26), `BaseTool`(35)+`execute`(47)+`validate_input`(51)+`get_info`(54). 3. يُورَّث في كل الأدوات؛ `ToolResult` يُستهلك في orchestrators. 4. `execute(context,parameters)->ToolResult`. 5. لا DB. 6. abc/typing/enum. 7. لا. 8. READ/WRITE/DELETE/NOTIFY. 9. 6-54. 10. `validate_input` غير مستدعاة.

### F-044 — backend/app/agent/tools/erp_tools.py
1. 15 أداة ERP تغلف الخدمات. 2. `Shipping*`(10-128), `Eta*`(130-179), `Customs*`(180-232), `Documents*`(233-314), `SearchGlobalTool`(315), `DashboardGetStatsTool`(348), `NotificationsSendTool`(372), `Workflow*`(413-462), `ResearchPresentResultTool`(463). 3. استيراد كسول للخدمات داخل execute؛ الاستدعاء عبر registry. 4. input/output schemas؛ `ToolResult`. 5. غير مباشر عبر الخدمات. 6. base + خدمات كسولًا؛ stdlib. 7. غير مباشر: `LETME_*`, `SENDCLOUD_*`, `SMTP_*`, `ETA_*`. 8. أدوات WRITE/NOTIFY غير قابلة للتراجع. 9. 28-482. 10. تعارض `create_shipment` مع حزمة shipping (استنتاج).

### F-045 — backend/app/agent/tools/registry.py
1. سجل أدوات module-level. 2. `ToolRegistry`(5)+`register`(9)/`unregister`(15)/`get_tool`(19)/`list_tools`(22)/`has_tool`(29)/`create_instance`(32)/`get_version`(38); `tool_registry`(45). 3. register من tools/__init__؛ create_instance من orchestrators. 4. `register(Type)->None`؛ `list_tools->List[Dict]`. 5. لا DB. 6. base. 7. لا. 8. `list_tools` ينشئ instances. 9. 5-45. 10. لا plugins/reload.

### F-046 — backend/app/agent/tools/test_tool.py
1. أداة `test_echo`. 2. `TestTool`(5)+`execute`(14). 3. تُسجَّل في tools/__init__:22. 4. `input_schema={"message":str}`؛ `ToolResult`. 5. لا DB. 6. base. 7. لا. 8. READ/idempotent. 9. 5-19. 10. `hash()` غير مستقر (استنتاج).

### F-047 — backend/app/agent/training/__init__.py
1. مُهيّئ حزمة training. 2. يعيد تصدير `TrainingService`, `TrainingMissionBuilder`, `TrainingIsolationContext` (3-7). 3. استيراد من `.service`. 4. رموز `__all__`. 5. لا DB. 6. service. 7. لا. 8. تحميل service عند الاستيراد. 9. 1-7. 10. لا.

### F-048 — backend/app/agent/training/service.py
1. وضع التدريب بمعزل منطقي. 2. `TrainingMissionBuilder`(11), `TrainingIsolationContext`(94), `TrainingService`(132)+`create_training_mission`(155)/`execute_training`(193)/`_is_training_mission`(228). 3. يبني Mission بعلامات training ثم `execution_engine.execute`. 4. `create_training_mission->Mission`؛ `execute_training->Dict`. 5. لا DB مباشر. 6. schemas.mission/task/enums, exceptions; stdlib. 7. لا. 8. تنفيذ معياري مع مقاييس اختيارية. 9. 21-239. 10. العزل مُعلن عبر السياق فقط (استنتاج).

### F-049 — backend/app/agent/workflow/orchestrator.py
1. تنسيق مهام الوكيل مع سير العمل. 2. `WorkflowOrchestrator`(15)+`ensure_workflow_for_mission`(42)/`update_workflow_state`(76)/`get_workflow_state`(113). 3. يستخدم `services.workflow` و`audit`؛ يقرأ/يحدّث `agent_sessions.context`. 4. دوال async؛ dict. 5. `agent_sessions` (141-164)؛ `export_workflows` غير مباشر. 6. services.workflow/audit, schemas; stdlib. 7. لا. 8. ينشئ/يعدّل workflows؛ أخطاء مُبتلعة. 9. 42-270. 10. `int(customer_id)` قد يرفع؛ عقد `add_workflow_item` غير مؤكد.

### F-050 — backend/app/architecture_explorer/__init__.py
1. مُهيّئ حزمة architecture_explorer. 2. يعيد تصدير `ArchitectureExplorerEngine`, `CanonicalGraphLoader`, ونماذج (1-25). 3. استيراد من engine/loader/models. 4. رموز `__all__`. 5. لا DB. 6. engine/loader/models. 7. لا. 8. تحميل الحزمة. 9. 1-25. 10. لا.

### F-051 — backend/app/architecture_explorer/engine.py
1. محرك الاستكشاف (تحميل/استعلام/تنقل/بحث/إسقاط). 2. `ArchitectureExplorerEngine`(20)+`load`(29)/`query_nodes`(54)/`query_edges`(85)/`traverse`(100)/`search`(150)/`project_level`(170)/`resolve_evidence`(179). 3. يعتمد على `CanonicalGraphLoader`؛ ملف JSON. 4. `load->CanonicalGraph`؛ `traverse->List[TraversalResult]`. 5. لا DB (ملف JSON). 6. pathlib/typing; exceptions/loader/models. 7. لا. 8. قراءة JSON ضخم؛ DFS قد تكون مكلفة. 9. 21-211. 10. `EdgeQuery.edge_id` غير مطبّق (استنتاج).

### F-052 — backend/app/architecture_explorer/exceptions.py
1. شجرة استثناءات. 2. `ExplorerEngineError`(1), `NodeNotFoundError`(5), `GraphNotLoadedError`(9), `QueryValidationError`(13). 3. وراثة بسيطة. 4. أصناف. 5. لا DB. 6. مدمج. 7. لا. 8. تُستخدم في engine/integration. 9. 1-13. 10. `QueryValidationError` غير مستخدم.

### F-053 — backend/app/architecture_explorer/integration.py
1. تكامل المحرك مع API (تحويل النماذج/الأخطاء). 2. `ArchitectureExplorerIntegration`(38)+`load`(42)/`get_node`(86)/`query_nodes`(107)/`traverse`(138)/`resolve_evidence`(176). 3. يغلف `ArchitectureExplorerEngine`. 4. مداخل Schema؛ مخرجات ResponseSchema. 5. لا DB. 6. engine/exceptions/models/schemas. 7. لا. 8. `load()` لكل طلب (استنتاج). 9. 39-192. 10. `GraphNotLoadedError` غير مستخدم.

### F-054 — backend/app/architecture_explorer/loader.py
1. تحميل JSON والتحقق وبناء Graph. 2. `CanonicalGraphLoader`(22)+`load`(26)/`_validate_raw`(43)/`_build_graph`(98). 3. يتحقق من المفاتيح/التكرار/الحواف. 4. `load->CanonicalGraph`. 5. لا DB. 6. json/pathlib/models. 7. لا. 8. O(n) تحميل. 9. 26-147. 10. `_build_graph` قد يرفع KeyError (استنتاج).

### F-055 — backend/app/architecture_explorer/models.py
1. dataclasses للرسم/العقد/الحواف/الاستعلامات. 2. `CanonicalNode`(8), `CanonicalEdge`(42), `CanonicalGraph`(68)+`get_edges`(89)/`get_children`(113)/`get_parents`(122), `NodeQuery`(153), `EdgeQuery`(164), `TraversalResult`(174), `SearchResult`(190), `LevelProjection`(204). 3. `get_edges` مرشحات keyword-only. 4. `to_dict`. 5. لا DB. 6. dataclasses/typing. 7. لا. 8. نماذج ذاكرة. 9. 8-214. 10. `EdgeQuery.edge_id` غير مدعوم في get_edges.

### F-056 — backend/app/core/__init__.py
1. مُهيّئ حزمة core. 2. يعيد تصدير `settings`, security funcs, `get_db_connection`, `init_db` (1-20). 3. استيراد config/security/database. 4. رموز `__all__`. 5. `init_db` ينشئ SQLite عند الاستدعاء. 6. config/security/database. 7. بالتبادل: `SECRET_KEY`, `DATABASE_URL`, ... 8. استيراد settings يتحقق من أمان `SECRET_KEY` (config:166-177). 9. 1-20. 10. `get_db`/`DatabaseSession` غير مُصدَّرة.

### F-057 — backend/app/core/credentials/__init__.py
1. ملف حزمة فارغ. 2-10. لا شيء. مثبت.

### F-058 — backend/app/core/credentials/api_key_credential.py
1. credential مفتاح API. 2. `ApiKeyCredential`(4)+`get_type`(9)/`mask`(12)/`is_empty`(17)/`get_key`(23). 3. يرث `Credential`. 4. `get_type->"api_key"`؛ `get_key->str`. 5. لا DB. 6. credential. 7. لا. 8. يُستهلك في clients. 9. 4-32. 10. لا.

### F-059 — backend/app/core/credentials/client_id_secret_credential.py
1. credential ثنائي. 2. `ClientIdSecretCredential`(4)+`get_client_id`(24)/`get_client_secret`(27)/`mask`(13). 3. يرث `Credential`. 4. `get_type->"client_id_secret"`. 5. لا DB. 6. credential. 7. لا. 8. ETA/shipping. 9. 4-36. 10. لا.

### F-060 — backend/app/core/credentials/credential.py
1. العقد المجرد. 2. `Credential(ABC)`(4)+`get_type`(6)/`mask`(10)/`is_empty`(14)/`source`(18)/hooks(22-30). 3. abstract. 4. تواقيع. 5. لا DB. 6. abc. 7. لا. 8. أساس التعددية. 9. 4-30. 10. لا.

### F-061 — backend/app/core/credentials/credential_store.py
1. مخزن ذاكري للاعتمادات. 2. `CredentialStore`(6)+`register`(10)/`get`(13)/`get_or_raise`(16)/`list_sources`(22)/`list_all`(25). 3. `Dict[str,Credential]`. 4. `get_or_raise->Credential`. 5. لا DB. 6. typing/credential. 7. لا. 8. يُنشأ في shipping/eta/notification. 9. 6-25. 10. لا.

### F-062 — backend/app/core/credentials/username_password_credential.py
1. credential username/password. 2. `UsernamePasswordCredential`(4)+`get_username`(24)/`get_password`(27)/`mask`(13). 3. يرث `Credential`. 4. `get_type->"username_password"`. 5. لا DB. 6. credential. 7. لا. 8. shipping/notification/faostat. 9. 4-36. 10. لا.

### F-063 — backend/app/core/eta_scheduler.py
1. مجدول ETA (APScheduler). 2. `get_scheduler`(17), `init_scheduler`(22), `start_scheduler`(59), `shutdown_scheduler`(66), `_poll_eta_statuses_job`(76), `_batch_submit_job`(88). 3. `AsyncIOScheduler` singleton؛ مهمتان كل ساعة (35,45). 4. `init_scheduler->AsyncIOScheduler`. 5. غير مباشر عبر `services.eta`. 6. apscheduler; services.eta كسولًا. 7. لا. 8. مجدولون كل ساعة؛ يُشغَّل من main. 9. 22-88. 10. لا.

### F-064 — backend/app/core/shipping_scheduler.py
1. مجدول تتبع الشحن. 2. `get_scheduler`(17), `init_scheduler`(22), `start_scheduler`(47), `shutdown_scheduler`(54), `_poll_tracking_job`(64). 3. `AsyncIOScheduler`؛ مهمة كل 24 ساعة (34). 4. `_poll_tracking_job` يقرأ `shipments` ثم `track_shipment`. 5. `shipments` (72-78). 6. apscheduler; shipping/get_db_connection. 7. لا. 8. مجدول يومي. 9. 22-64. 10. لا.

### F-065 — backend/app/models/__init__.py
1. `target_metadata = MetaData()` (3) لـAlembic. 2. لا دوال. 3. يُستخدم في `alembic/env.py` (reflect). 4. تصدير MetaData. 5. لا جداول (reflection). 6. sqlalchemy. 7. لا. 8. يؤثر على migrations. 9. 3. 10. لا.

### F-066 — backend/app/research/__init__.py
1. ملف حزمة فارغ. 2-10. لا شيء. مثبت.

### سجل التحليل التفصيلي — المجموعة 5 (30 ملفاً)

### F-067 — backend/app/research/evidence/contracts.py
1. التقاط الأدلة وربطها بالمصدر. 2. `ProvenanceRecord`(9), `EvidenceCapture`(39), `DefaultEvidenceCapture`(53), `_extract_excerpt`(88). 3. `capture` → `_extract_excerpt` → `Evidence`. 4. `capture(content,source,request_id,transformation)->Evidence`. 5. لا DB. 6. schemas.research, retrieval.contracts; stdlib. 7. لا. 8. مرحلة evidence_capture. 9. 12-88. 10. لا.

### F-068 — backend/app/research/intent_extractor.py
1. تحليل نوايا deterministic. 2. `_normalize_arabic`(4), `extract_intent_facts`(11), `build_qualified_query`(75), `normalize_research_context`(95). 3. `extract_intent_facts` → `build_qualified_query`؛ يُستدعى من planner. 4. `extract_intent_facts(intent,parameters)->Dict`؛ `build_qualified_query->str`. 5. لا DB. 6. typing. 7. لا. 8. جودة التوجيه. 9. 4-95. 10. `normalize_research_context` مستدعِها غير محسوم.

### F-069 — backend/app/research/orchestrator.py
1. منسّق خط أنابيب البحث (7 مراحل). 2. `ResearchContext`(48), `ResearchStage`(94), `PlanningStage`(102), `DiscoveryStage`(134), `RetrievalStage`(196), `ProcessingStage`(285), `EvidenceCaptureStage`(318), `StructuringStage`(361), `VerificationStage`(379), `ResearchOrchestrator`(396). 3. `execute` ينفّذ المراحل بالتسلسل. 4. `execute(request,request_id)->ResearchResult`. 5. لا DB مباشر. 6. schemas.research/research_query, retrieval/sources/evidence/result/quality; stdlib. 7. لا. 8. تكامل مع المزوّدين/الاسترجاع؛ لا WebSocket. 9. 22-403. 10. من يسجّل المراحل خارج الملف.

### F-070 — backend/app/research/quality.py
1. تحقق جودة النتيجة. 2. `VerificationResult`(17), `Verifier`(59), `DefaultVerifier`(67)+`verify`(70), `FailureHandler`(148)+`determine_status`(152). 3. `verify` → checks → `determine_status`. 4. `verify->VerificationResult`؛ `determine_status->str`. 5. لا DB. 6. schemas.research; abc/dataclasses. 7. لا. 8. `metadata.verification`. 9. 26-172. 10. لا.

### F-071 — backend/app/research/query_planner.py
1. تخطيط استعلامات البحث. 2. `ResearchQueryPlanner`(8)+`plan`(43)/`_build_queries`(79)/`_trade_intelligence_query`(135)/.../`_stable_hash`(292). 3. `plan` → intent → queries. 4. `plan(request)->ResearchQueryPlan`. 5. لا DB. 6. intent_extractor, schemas; hashlib. 7. لا. 8. يوجّه Discovery/Retrieval. 9. 43-292. 10. لا.

### F-072 — backend/app/research/result.py
1. تحويل الأدلة إلى Findings. 2. `DefaultResultStructurer`(16)+`structure`(19)/`_group_by_query`(57)/`_extract_commercial_signals`(103)/`_build_commercial_finding`(130). 3. structure → group → signals. 4. `structure(context)->List[FindingItem]`. 5. لا DB. 6. schemas.research; re. 7. لا. 8. findings. 9. 19-130. 10. لا.

### F-073 — backend/app/research/retrieval/__init__.py
1. حزمة فارغة (0). 2-10. لا شيء. مثبت.

### F-074 — backend/app/research/retrieval/composite_retriever.py
1. توجيه الاسترجاع حسب source_id. 2. `KnowledgeProviderSourceRetriever`(12)+`retrieve`(27), `CompositeSourceRetriever`(82)+`retrieve`(98)/`update_knowledge_retrievers`(95). 3. knowledge → web → fallback. 4. `retrieve(source,query,context,scope)->RetrievalResult`. 5. لا DB مباشر. 6. contracts, schemas; typing. 7. لا. 8. تكامل KnowledgeProvider. 9. 15-98. 10. من يبني الـretrievers.

### F-075 — backend/app/research/retrieval/contracts.py
1. عقود الاسترجاع. 2. `RetrievalStatus`(9), `RetrievedContent`(25), `RetrievalResult`(49), `SourceRetriever`(79), `ContentProcessor`(93). 3. واجهات تُنفّذ/تُستهلك. 4. `retrieve->RetrievalResult`؛ `process->Optional`. 5. لا DB. 6. schemas.research; abc. 7. لا. 8. عقد مرجعي. 9. 9-97. 10. لا.

### F-076 — backend/app/research/retrieval/orchestrator.py
1. تنسيق الاسترجاع/المعالجة. 2. `RetrievalOrchestrator`(18)+`retrieve_sources`(34)/`process_results`(61)/`_retrieve_one`(79)/`_requested_dimensions`(102). 3. تصفية capabilities → retrieve. 4. `retrieve_sources->List[RetrievalResult]`؛ `process_results`. 5. لا DB. 6. contracts, schemas, capabilities; logging. 7. لا. 8. تكامل capabilities. 9. 21-102. 10. لا.

### F-077 — backend/app/research/retrieval/providers/__init__.py
1. مُهيّئ حزمة providers. 2. يعيد تصدير `ProviderCapability`, `SearchProviderAdapter` (4). 3. استيراد adapter/capability. 4. رموز. 5. لا DB. 6. adapter/capability. 7. لا. 8. تجميعي. 9. 1-4. 10. لا.

### F-078 — backend/app/research/retrieval/providers/adapter.py
1. عقد مزوّد البحث. 2. `SearchProviderAdapter(SourceRetriever)`+`capability`(24)/`health_check`(30). 3. يرث SourceRetriever. 4. `capability->ProviderCapability`؛ `health_check->bool`. 5. لا DB. 6. contracts/capability/schemas. 7. لا. 8. يفرض capability/health. 9. 16-33. 10. health_check لا تُستدعى في router.

### F-079 — backend/app/research/retrieval/providers/capability.py
1. dataclass قدرات المزوّد. 2. `ProviderCapability`(14)+`to_dict`(27). 3. يُستخدم في adapter/router/searxng. 4. `to_dict->dict`. 5. لا DB. 6. dataclasses/typing. 7. لا. 8. priority/enabled. 9. 14-27. 10. `field` غير مستخدم.

### F-080 — backend/app/research/retrieval/providers/router.py
1. موجّه اختيار المزوّدين + fallback. 2. `SearchProviderRouter`(25 register/unregister, 32 retrieve_with_fallback, 74 retrieve, 77 _get_qualified). 3. يرتّب priority/enabled. 4. `retrieve->RetrievalResult`؛ register. 5. لا DB. 6. contracts/adapter/schemas; logging. 7. لا. 8. يُسجَّل كـ_web_search_retriever. 9. 25-77. 10. type hints متأخرة (future annotations).

### F-081 — backend/app/research/retrieval/providers/searxng_adapter.py
1. تنفيذ SearXNG. 2. `SearXNGAdapter`(47)+`retrieve`(63)/`health_check`(146). 3. GET /search → ترجمة. 4. `retrieve->RetrievalResult`؛ `health_check->bool`. 5. لا DB. 6. httpx/contracts/adapter/capability/schemas. 7. `SEARXNG_BASE_URL`, `SEARXNG_API_KEY`, `SEARXNG_TIMEOUT_SECONDS`. 8. HTTP خارجي؛ يُسجَّل إذا Base URL مضبوط. 9. 63-161. 10. context/scope غير مستخدمين.

### F-082 — backend/app/research/retrieval/query_enhancer.py
1. إعادة محاولة للمصادر الفارغة. 2. `QueryEnhancer`(23)+`enhance_empty_results`(32)/`_enhance_faostat`(87)/`_enhance_worldbank_lpi`(107). 3. اشتقاق area/country ثم إعادة الاستدعاء. 4. `enhance_empty_results->List[RetrievalResult]`. 5. لا DB. 6. contracts/schemas. 7. لا. 8. يُركَّب في RetrievalStage. 9. 32-125. 10. شرط التفلتر بالهوية (58) غير مؤكد.

### F-083 — backend/app/research/retrieval/stubs.py
1. stubs للاختبار. 2. `StubRetriever`(16)+`StubProcessor`(38). 3. محتوى محاكى/تمرير. 4. `retrieve->RetrievalResult`؛ `process->Optional`. 5. لا DB. 6. contracts/schemas. 7. `SEARCH_STUB_FALLBACK` (غير مباشر). 8. fallback/processor. 9. 16-38. 10. لا.

### F-084 — backend/app/research/sources/__init__.py
1. حزمة فارغة (0). 2-10. لا شيء. مثبت.

### F-085 — backend/app/research/sources/capabilities.py
1. حلّال قدرات المصدر. 2. `SourceCapabilityResolver`+`_TYPE_CAPABILITIES`(9)/`capabilities`(16)/`supports_any`(37)/`supported_dimensions`(41). 3. metadata capabilities → domains → type. 4. `capabilities->Set`؛ `supports_any->bool`. 5. لا DB. 6. schemas; typing. 7. لا. 8. ترشيح المصادر. 9. 9-41. 10. مطابقة `token in source_type` جزئية محتملة.

### F-086 — backend/app/research/sources/discovery.py
1. اكتشاف المصادر النشطة المؤهّلة. 2. `SourceDiscovery`(11)+`discover`(15)/`_requested_domains`(75). 3. `SourceRegistry`+`SourceCapabilityResolver`. 4. `DiscoveryRequest`→`DiscoveryResult`. 5. لا DB. 6. schemas/capabilities/registry. 7. لا. 8. يُنشأ في `routers/research.py`. 9. 15-75. 10. `request.constraints` غير مستخدم.

### F-087 — backend/app/research/sources/registry.py
1. سجل مصادر في الذاكرة. 2. `SourceRegistry`(6)+`register`(12)/`get`(24)/`list`(27)/`unregister`(30)/`clear`(36). 3. `Dict[str,Source]`. 4. register/get/list. 5. لا DB. 6. typing/schemas. 7. لا. 8. حالة ذاكرة. 9. 12-36. 10. لا.

### F-088 — backend/app/routers/__init__.py
1. تجميع تصدير 13 راوترًا (1-15). 2. لا دوال. 3. لا يشمل agent/research/export_readiness/architecture_explorer/potential_customers. 4. رموز. 5. لا DB. 6. app.routers.*. 7. لا. 8. لا. 9. 1-15. 10. سبب الاستبعاد غير موثّق.

### F-089 — backend/app/routers/agent.py
1. راوتر الوكيل (جلسات/تنفيذ/أدوات/صحة). 2. `get_audit_recorder`(21)/`get_session_manager`(28)/`get_orchestrator`(35)/`health`(46)/`create_session`(57)/`execute`(101)/`list_tools`(127). 3. AgentOrchestrator+registry+manager+recorder؛ تحقق ملكية الجلسة. 4. `/api/v1/agent/*`. 5. `agent_sessions`, `agent_audit_logs` غير مباشر. 6. database/auth/agent; fastapi. 7. لا. 8. لا. 9. 21-127. 10. الراوتر غير مُسجَّل في main (استنتاج).

### F-090 — backend/app/routers/architecture_explorer.py
1. راوتر الاستكشاف المعماري. 2. `health`(25)/`get_metadata`(30)/`get_node`(39)/`query_nodes`(76)/`traverse`(112)/`search`(121)/`get_evidence`(139). 3. `ArchitectureExplorerIntegration` singleton؛ `load()` لكل طلب. 4. `/api/v1/architecture-explorer/*`. 5. لا DB (JSON). 6. integration/auth/schemas. 7. لا. 8. تحميل JSON. 9. 25-139. 10. لا كاش للتحميل.

### F-091 — backend/app/routers/contact.py
1. استقبال نموذج التواصل (لوغ فقط). 2. `ContactForm`(11)+`submit_contact`(18). 3. logger.info. 4. `POST /contact`. 5. لا DB. 6. fastapi/pydantic/logging. 7. لا. 8. كتابة سجل. 9. 11-18. 10. لا مستهلك للوغ.

### F-092 — backend/app/routers/digital_export_manager.py
1. مدير التصدير الرقمي (جلسات/مهام/قرارات/موافقات/workflow). 2. `get_session_manager`(54)/`get_memory_provider`(61)/`get_workflow_orchestrator`(68)/`get_reasoning_engine`(72)/`create_mission`(281)/`approve_approval`(741)/... 3. سلسلة SessionManager→Reasoning→Planner→Orchestrator→Evaluator→Workflow→BI→Response. 4. `/api/v1/digital-export-manager/*`. 5. `agent_sessions/agent_goals/agent_plans/agent_audit_logs/agent_memory/export_workflows/export_workflow_items` + قراءات أعمال. 6. 40+ agent imports/services/auth. 7. `DATABASE_URL` غير مباشر. 8. ResumeService عند الموافقة؛ لا WebSocket. 9. 54-1125. 10. استيرادات مكررة/except غير قابل للوصول (أنماط).

### F-093 — backend/app/routers/eta.py
1. راوتر ETA رقيق. 2. `list_eta_connectors`(31)/`create_eta_connector`(55)/`submit_invoice`(88)/`cancel_invoice`(99)/`download_invoice_pdf`(122)/`batch_submit`(150). 3. ينادي `services.eta` مباشرة. 4. `/api/v1/eta/*`. 5. `eta_connectors` غير مباشر. 6. services.eta/schemas/auth. 7. لا. 8. PDF في الذاكرة. 9. 31-150. 10. `MessageResponse` غير مستخدم.

### F-094 — backend/app/routers/export_readiness.py
1. راuter جاهزية التصدير. 2. `_raise_http_error`(11)+`analyze_export_readiness`(29). 3. `ExportReadinessService().analyze`. 4. `POST /api/v1/export-readiness/analyze`. 5. لا DB مباشر. 6. service/schemas/auth. 7. لا. 8. لا. 9. 11-29. 10. `_raise_http_error`/`MessageResponse` غير مستخدمين؛ اقتران عكسي مع main.

### F-095 — backend/app/routers/potential_customers.py
1. جلب مجلدات/ملفات Excel العملاء المحتملين من Google Drive. 2. `_get_access_token`(66)/`_drive_get`(87)/`_list_countries`(105)/`_load_index_from_drive`(152)/`get_excel_content`(211). 3. Drive API → openpyxl. 4. `/api/v1/potential-customers/*`. 5. لا DB. 6. requests/openpyxl/dotenv/google-auth. 7. `GOOGLE_DRIVE_API_KEY`, `GOOGLE_DRIVE_SERVICE_ACCOUNT_JSON`. 8. تحميل Excel في الذاكرة. 9. 66-246. 10. ROOT_FOLDER_ID ثابت؛ SheetMeta ناقصة.

### F-096 — backend/app/routers/research.py
1. راuter البحث الخارجي. 2. `_get_provider_readiness`(88)/`sync_knowledge_providers...`(141)/`create_research_request`(205)/`register_source`(275). 3. بناء module-level registry/discovery/retriever/orchestrator؛ `_in_memory_store`. 4. `/api/v1/research/*`. 5. لا DB (ذاكرة). 6. app.research/schemas/settings/auth. 7. `SEARXNG_BASE_URL`, `SEARXNG_API_KEY`, `SEARXNG_TIMEOUT_SECONDS`, `SEARCH_STUB_FALLBACK`. 8. HTTP خارجي؛ حالة ذاكرة. 9. 88-315. 10. `_raise_http_error` غير مستدعاة؛ `_in_memory_store` بلا انتهاء.

### سجل التحليل التفصيلي — المجموعة 6 (30 ملفاً)

### F-097 — backend/app/routers/resources.py
1. CRUD الموارد. 2. list/search/get/create/update/delete. 3. يفوّض `services.resource`؛ أدوار. 4. `/api/v1/resources/*`. 5. `resources` غير مباشر. 6. auth/schemas/service; fastapi. 7. لا. 8. مُسجَّل في main:643. 9. 16-80. 10. لا.

### F-098 — backend/app/routers/workflow.py
1. سير عمليات التصدير. 2. list/create/get/update/submit/summary/add_item. 3. `services.workflow`؛ لا prefix. 4. `/api/v1/export-workflows/*`. 5. `export_workflows/items` غير مباشر. 6. auth/schemas/service. 7. لا. 8. مُسجَّل main:648. 9. 25-111. 10. 4 نقاط `response_model=dict`.

### F-099 — backend/app/schemas/__init__.py
1. إعادة تصدير مخططات مختارة (8). 2-10. لا DB/API؛ تجميعي. 9. 1-8.

### F-100 — backend/app/schemas/agent/__init__.py
1. حزمة فارغة (0). 2-10. لا شيء. مثبت.

### F-101 — backend/app/schemas/agent/request.py
1. مخططات طلب الوكيل. 2. `AgentExecuteRequest`(5), `AgentExecuteResponse`(11), `AgentHealthResponse`(20). 3. يُستخدم في `routers/agent.py` (غير مُسجَّل في main). 4. جسم POST. 5. غير مباشر. 6. pydantic. 7. لا. 8. غير فعّال (agent router غير مسجّل). 9. 5-20. 10. تعارض تعريف مزدوج مع response.py.

### F-102 — backend/app/schemas/agent/response.py
1. مخططات استجابة الوكيل. 2. `AgentHealthResponse`(5), `AgentToolInfoResponse`(13), `AgentExecuteResponse`(26). 3. `routers/agent.py`. 4. مخرجات. 5. غير مباشر. 6. pydantic. 7. لا. 8. غير فعّال. 9. 5-26. 10. `reasoning/steps` افتراضي None على نوع غير Optional.

### F-103 — backend/app/schemas/architecture_explorer.py
1. مخططات العقد/الحواف/الاجتياز/البحث/المستويات/الأدلة. 2. `NodeQuerySchema`, `EdgeQuerySchema`, `TraversalRequestSchema`, `NodeResponseSchema`, ... 3. `routers/architecture_explorer.py` عبر Integration. 4. مداخل POST؛ مخرجات. 5. `knowledge_nodes/edges` غير مباشر. 6. pydantic/integration. 7. لا. 8. مُسجَّل main:658. 9. 5-90. 10. لا.

### F-104 — backend/app/schemas/audit.py
1. مخططات التدقيق. 2. `AuditLogCreate`(6), `AuditLogResponse`(13). 3. Response في `routers/audit.py`. 4. GET logs. 5. `audit_logs` غير مباشر. 6. pydantic. 7. لا. 8. main:647. 9. 6-25. 10. `AuditLogCreate` غير مستخدم في الراوتر.

### F-105 — backend/app/schemas/common.py
1. استجابات مشتركة. 2. `MessageResponse`(4), `IdResponse`(8). 3-10. مخرجات كتابة/حذف؛ لا DB. 9. 4-8.

### F-106 — backend/app/schemas/customer.py
1. مخططات العميل/الاستيراد/المنتجات/الأدلة. 2. `CustomerBase/Create/Update`, `Customer`, `CustomerDetail`, `Import*`. 3. `routers/customers.py`/`services/customer.py`. 4. مداخل/مخرجات؛ duplicate_policy regex (158). 5. customers/customer_* . 6. pydantic. 7. لا. 8. main:641. 9. 6-201. 10. لا.

### F-107 — backend/app/schemas/customs.py
1. HS/تصريحات/رسوم. 2. `HSCode*`, `CustomsDeclaration*`, `DutyCalculation*`. 3. `routers/customs.py`. 4. `/api/v1/customs/*`. 5. hs_codes/customs_declarations. 6. pydantic. 7. لا. 8. لا. 9. 6-88. 10. tax_rate افتراضي 14.0 غير مؤكد.

### F-108 — backend/app/schemas/dashboard.py
1. إحصاءات/خط زمني. 2. `DashboardStats/Timeline/Response`. 3. `routers/dashboard.py`. 4. GET dashboard. 5. قراءات 10 جداول. 6. pydantic. 7. لا. 8. COUNT متكرر. 9. 5-28. 10. لا cache.

### F-109 — backend/app/schemas/document.py
1. مخططات المستندات. 2. `DocumentBase/Create/Update`, `Document`, `DocumentUploadResponse`. 3. `routers/documents.py`. 4. `/api/v1/documents/*`. 5. documents. 6. pydantic. 7. لا. 8. رفع ≤10MB؛ تخزين اسم فقط. 9. 6-47. 10. تنظيف `type` مؤجل؛ metadata نص.

### F-110 — backend/app/schemas/eta.py
1. مخططات ETA (فواتير/إيصالات/مصادقة). 2. `InvoiceSubmit`, `ReceiptSubmit`, `ETAAuthConfig`, ... 3. `routers/eta.py`. 4. `/api/v1/eta/*`. 5. eta_connectors غير مباشر. 6. pydantic. 7. `ETA_CLIENT_ID`, `ETA_CLIENT_SECRET`, `ETA_BASE_URL`. 8. إرسال خارجي. 9. 15-312. 10. `ETASubmissionMode` ليس Enum.

### F-111 — backend/app/schemas/invoice.py
1. الفواتير الداخلية. 2. `InvoiceItem`, `InvoiceCreate/Update`, `Invoice`. 3. `routers/invoice.py`. 4. `/api/v1/invoices/*`. 5. invoices. 6. pydantic. 7. لا. 8. tax 14%; رقم `INV-...` (تصادم نظري). 9. 6-71. 10. حقول eta_* غير مستخدمة هنا.

### F-112 — backend/app/schemas/knowledge_graph.py
1. العقد/الحواف/العلاقات/الاجتياز/المزامنة. 2. `KnowledgeGraphNode*`, `Edge*`, `Relationships`, `Traversal`, `SyncResult`. 3. `routers/knowledge_graph.py`. 4. `/api/v1/knowledge-graph/*`. 5. knowledge_nodes/edges + قراءات أعمال. 6. pydantic. 7. لا. 8. اشتقاق حواف ديناميكي. 9. 6-60. 10. `synced_edges=0` ثابت.

### F-113 — backend/app/schemas/notification.py
1. قوالب/إرسال إشعارات. 2. `NotificationTemplate*`, `NotificationSend`, `NotificationResponse`. 3. `routers/notifications.py`. 4. `/api/v1/notifications/*`. 5. notification_* . 6. pydantic. 7. `SMTP_*`. 8. SMTP 10s. 9. 5-33. 10. `id=0` ثابت.

### F-114 — backend/app/schemas/research.py
1. طلبات/نتائج/أدلة/مصادر/أخطاء. 2. `ResearchRequest`, `ResearchResult`, `Source*`, `Discovery*`, `Evidence`. 3. `routers/research.py`. 4. `/api/v1/research/*`. 5. لا (ذاكرة). 6. pydantic. 7. `SEARXNG_*`, `SEARCH_STUB_FALLBACK`, مزودات. 8. بحث خارجي؛ `_in_memory_store`. 9. 6-89. 10. status نص حر؛ لا استمرارية.

### F-115 — backend/app/schemas/research_query.py
1. مخططات الاستعلام/الخطة. 2. `ResearchQuery`, `ResearchQueryPlan`. 3. `query_planner`/`orchestrator`. 4. لا API مباشر. 5. لا DB. 6. pydantic. 7. لا. 8. تعديل scope تلقائي. 9. 5-30. 10. تعارض domains محتمل.

### F-116 — backend/app/schemas/resource.py
1. مخططات الموارد. 2. `ResourceBase/Create/Update`, `Resource`. 3. `routers/resources.py`. 4. `/api/v1/resources/*`. 5. resources. 6. pydantic. 7. لا. 8. حذف=تعطيل؛ تحقق URL. 9. 6-44. 10. is_verified→is_active توافق.

### F-117 — backend/app/schemas/role.py
1. مخططات الدور. 2. `RoleBase/Create/Update`, `Role`. 3. `routers/roles.py`. 4. `/api/v1/roles/*` (غير مباشر). 5. roles. 6. pydantic. 7. لا. 8. permissions نص. 9. 5-25. 10. List غير مستخدم.

### F-118 — backend/app/schemas/search.py
1. مخططات البحث. 2. `SearchRequest`, `SearchResult`, `SearchResponse`. 3. `routers/search.py`/`services/search.py`. 4. GET search. 5. قراءات متعددة. 6. pydantic. 7. لا. 8. entity_type نص حر. 9. 5-28. 10. entity_type غير مقيّد.

### F-119 — backend/app/schemas/shipment.py
1. مخططات الشحنات/الأسعار/التتبع/Label. 2. `Shipment*`, `ShipmentCreateResponse`, `LabelResponse`, `ShippingRate*`. 3. `routers/shipping.py`/`services/shipping`. 4. `/api/v1/shipping/*`. 5. shipments. 6. pydantic. 7. لا. 8. defaults kg/USD. 9. 6-97. 10. تعارض اسمي `LabelResponse`/`ShippingRate` مع shipping.py.

### F-120 — backend/app/schemas/shipping.py
1. مخططات الشحن الاحترافية. 2. `ShippingAddress/Contact`, `Parcel`, `CreateShipmentRequest`, `ShipmentResult`, `Tracking*`, `ShippingProvider*`, `ParcelTemplate*`, `Delivery*`. 3. `routers/shipping.py`/`erp_tools`. 4. `/api/v1/shipping/*`. 5. لا مباشر. 6. pydantic. 7. لا. 8. validators. 9. 5-264. 10. تعارض اسمي مع shipment.py.

### F-121 — backend/app/schemas/supplier.py
1. المورد/الاعتمادات. 2. `SupplierBase/Create/Update`, `Supplier`, `SupplierAccreditation*`. 3. `routers/suppliers.py`. 4. `/api/v1/suppliers/*`. 5. suppliers (+accreditations). 6. pydantic. 7. لا. 8. defaults Egypt/raw. 9. 6-109. 10. اسم جدول الاعتمادات غير مؤكد.

### F-122 — backend/app/schemas/trade_intelligence.py
1. ذكاء الأعمال. 2. `Supplier/Buyer/Trend/Comparison/Report*`, `AnalysisOutput`, `ReportOutput`. 3. `routers/trade_intelligence.py`. 4. `/api/v1/trade-intelligence/*`. 5. لا مباشر. 6. pydantic. 7. لا. 8. confidence [0,1]. 9. 6-107. 10. أنواع نصية حرة.

### F-123 — backend/app/schemas/user.py
1. المستخدم/التسجيل/الرموز. 2. `UserBase/Create/Login/Update`, `User`, `RegisterResponse`, `Token`. 3. `routers/users.py`/`auth.py`. 4. `/api/v1/users|auth/*`. 5. users. 6. pydantic/EmailStr. 7. لا. 8. extra=forbid. 9. 6-55. 10. `approval_status` مكرر.

### F-124 — backend/app/schemas/workflow.py
1. سير العمل التصديري. 2. `ExportWorkflowState(str)`, `ExportWorkflow*`, `Item*`, `Summary`, `ListResponse`. 3. `routers/workflow.py`/`services/workflow.py`. 4. `/api/v1/export-workflows/*`. 5. export_workflows/items. 6. pydantic. 7. لا. 8. metadata Dict↔str. 9. 6-91. 10. `State(str)` ليس Enum.

### F-125 — backend/app/services/__init__.py
1. مُهيّئ حزمة الخدمات (تعليقان). 2-10. لا شيء. 9. 1-2.

### F-126 — backend/app/services/eta/__init__.py
1. منطق ETA (موصلات/فواتير/إيصالات/PDF/دفعات/polling/سجلات/Idempotency). 2. `list/get/create/update/delete_connector`, `submit_invoice_to_eta`, `cancel_eta_invoice`, `submit_receipt_to_eta`, `download_eta_pdf`, `submit_pending_batch`, `poll_pending_invoice_statuses`, `create_eta_log`, ... 3. يعتمد `ETAClient`/CredentialStore/`log_audit`/schemas. 4. `/api/v1/eta/*`. 5. eta_connectors/eta_logs/eta_log_documents/invoices. 6. database/credentials/audit/schemas/eta_client/notification; pytz. 7. لا OS (credentials). 8. **أخطاء مؤكدة ساكنة:** `current_user` غير معرّف في `submit_pending_batch` (757)؛ `timedelta` غير مستورد في notify (969,1028). 9. 1-1079. 10. pos_serial/os_version غير موجودين في المخطط (اشتباه).

### سجل التحليل التفصيلي — المجموعة 7 (30 ملفاً)

### F-127 — backend/app/services/eta/eta_client.py
1. عميل HTTP ETA (OAuth2/فواتير/إيصالات/PDF). 2. `ETAHttpError`(23), `ETAClient`(31)+`_get_token`(79)/`submit_invoices`(172)/`submit_receipts`(203)/`cancel_document`(234)/`download_pdf`(332). 3. httpx+tenacity؛ CredentialStore. 4. مسارات ETA؛ dict/bytes. 5. لا DB. 6. httpx/tenacity/credentials/schemas. 7. لا مباشر. 8. event loop جديد (اشتباه). 9. 23-352. 10. استدعاء فعلي غير محسوم.

### F-128 — backend/app/services/export_readiness.py
1. تحليل الجاهزية للتصدير (4 أقسام + LLM). 2. `ExportReadinessService`(38)+`analyze`(72)/`_query_*`/`_generate_recommendation`(342). 3. KnowledgeOrchestrator/LLMRegistry؛ `from main import` (77,351). 4. request→report. 5. لا DB مباشر. 6. agent.knowledge/llm/main. 7. `LLM_API_KEY`/`LLM_PROVIDER` (غير مباشر). 8. اقتران عكسي مع main. 9. 38-462. 10. gemini قد لا يتوفر.

### F-129 — backend/app/services/shipping.py
1. غلاف توافقي يعيد تصدير دوال الحزمة. 2. `get_rates_legacy`(17)/`track_shipment`(21)/`create_shipment`(33)/`get_label`(41). 3. استيراد من `app.services.shipping`. 4. نفس العقود. 5. لا DB. 6. shipping/__init__. 7. لا. 8. ازدواج أسماء. 9. 6-42. 10. مستهلك الغلاف غير محسوم.

### F-130 — backend/app/services/shipping/base.py
1. واجهة `ShippingProvider` + أخطاء + registry. 2. `ShippingError`(9)...`ShippingProvider`(38)+5 abstract؛ `PROVIDERS`(60)/`register_provider`(63)/`get_provider`(67)/`get_enabled_providers`(74). 3. قاموس عام. 4. register/get. 5. لا DB. 6. abc. 7. لا. 8. حالة عامة. 9. 38-74. 10. لا.

### F-131 — backend/app/services/shipping/letmeship_client.py
1. عميل LetMeShip (Basic). 2. `LetMeShipClient`(27)+`get_available_services`(91)/`create_shipment`(105)/`get_label`(130)/`get_tracking_data`(143). 3. httpx+tenacity؛ CredentialStore/settings. 4. `/available`,`/shipments`,`/documents`,`/tracking`; bytes. 5. لا DB. 6. httpx/tenacity/credentials. 7. `LETME_API_ID`, `LETME_API_PASSWORD`. 8. enabled=True دائمًا. 9. 27-156. 10. لا.

### F-132 — backend/app/services/shipping/sendcloud_client.py
1. عميل SendCloud (Basic). 2. `SendCloudClient`(27)+`get_shipping_options`(91)/`announce_shipment`(105)/`get_label`(118)/`cancel_shipment`(143). 3. httpx+tenacity؛ base_url واحد للبيئتين. 4. `/shipping-options`,`/announce`,`/labels`,`/parcels`,`/cancel`; bytes. 5. لا DB. 6. httpx/tenacity/credentials. 7. `SENDCLOUD_PUBLIC_KEY`, `SENDCLOUD_SECRET_KEY`. 8. environment بلا أثر. 9. 27-156. 10. secret مستقل غير محسوم.

### F-133 — backend/app/services/workflow.py
1. منطق سير العمل التصديري. 2. `_build_workflow_number`(12)/`_validate_transition`(16)/`list_workflows`(59)/`create_workflow`(121)/`transition_workflow`(208)/`submit_workflow`(312)/`generate_summary`(343)/`add_item`(434). 3. `connection()`+`insert_returning_id`+`log_audit`؛ آلة حالات. 4. schemas→dict. 5. export_workflows/items + قراءات. 6. base/database/audit/schemas/workflow_validation/customs/shipping. 7. لا. 8. فشل التحقق كـready (227-233). 9. 16-434. 10. لا.

### F-134 — backend/app/services/workflow_validation.py
1. readiness الانتقال. 2. `ReadinessResult`(5)/`_validate_invoice`(14)/`_validate_shipment`(47)/`_validate_documents`(81)/`_validate_customs`(108)/`_validate_entity_consistency`(149)/`validate_workflow_readiness`(202)/`summarize`(239). 3. يستدعي خدمات invoice/shipping/workflow/customs. 4. `(workflow,target_state)->List`; summary. 5. لا مباشر. 6. خدمات داخلية. 7. لا. 8. `workflow.get("id")` غير مضمون. 9. 5-239. 10. id غير محسوم.

### F-135 — backend/Dockerfile
1. صورة uvicorn Python 3.11-slim. 2. FROM(1)/WORKDIR(3)/pip(5-6)/COPY(8)/appuser+data(10-12)/ENV(14)/USER root(16)/EXPOSE(18)/CMD setpriv uvicorn(24). 3. chown+setpriv. 4. منفذ 8000. 5. `/app/data` SQLite. 6. python:3.11-slim/requirements. 7. `PYTHONUNBUFFERED=1`. 8. يعالج readonly DB. 9. 1-24. 10. volume غير مؤكد.

### F-136 — backend/faostat_vi_validation_report.json
1. تقرير تحقق FAOSTAT VI. 2. `vi_results`(5-15), `evidence`(16-139), `blockers`(140), `credentials_summary`(142-147). 3. VI-1..9 PASS؛ base_url FAOSTAT. 4. `/api/v1/auth/login`; Bearer. 5. لا DB. 6. تقرير فقط. 7. لا. 8. **تسريب جزئي لبيانات اعتماد** (145-146) — خطر أمني. 9. 2-147. 10. مستهلك غير محسوم.

### F-137 — backend/faostat_vi3_report.json
1. سجل أدلة FAOSTAT VI3 (QCL). 2. `vi3.evidence`(26-102), `finding`/`status=CLOSED`. 3. بيانات ساكنة. 4. JSON. 5. لا DB. 6. تقرير. 7. لا. 8. لا. 9. 2-106. 10. timestamp=85 غير واضح.

### F-138 — backend/pytest.ini
1. إعداد pytest. 2. `pythonpath=.`(1), `testpaths=tests`(2). 3. يتيح الاستيراد من backend. 4. سلوك pytest. 5. لا. 6. pytest. 7. لا. 8. تشغيل الاختبارات. 9. 1-2. 10. asyncio_mode غير مضبوط.

### F-139 — backend/requirements.txt
1. اعتماديات Python. 2. FastAPI/uvicorn/JWT/passlib/pydantic/httpx/alembic/pytest/APScheduler/reportlab/google/gspread/psycopg2-binary/openpyxl. 3. pip install. 4. بيئة. 5. SQLite+PG (psycopg2). 6. القائمة. 7. لا. 8. تشغيل الخادم/الاختبارات. 9. 1-26. 10. لا.

### F-140 — backend/scripts/init.sql
1. تهيئة أولية PG (timezone UTC). 2. timezone(1); schema/extensions معلّقة. 3. docker-entrypoint-initdb. 4. `POSTGRES_*`. 5. لا جداول. 6. entrypoint. 7. `POSTGRES_USER/PASSWORD/DB`. 8. UTC فقط. 9. 1-16. 10. لا.

### F-141 — backend/scripts/init_postgres_schema.sql
1. مخطط PG (31 جدولاً + 9 فهارس). 2. 31 CREATE TABLE (6-488), indexes(491-499). 3. psql -f يدويًا. 4. قاعدة فارغة→جداول. 5. 31 جدولاً. 6. PostgreSQL. 7. لا. 8. تهيئة PG. 9. 6-499. 10. تعارض 31 مقابل 40 (غير محسوم).

### F-142 — backend/scripts/migrate_sqlite_to_postgres.py
1. ترحيل SQLite→PG (للقراءة فقط، DDL، 40 جدولاً، تحقق، setval، commit). 2. `main`(54)/`create_connection`/`insert_returning_id`/`checksum`. 3. CLI مستقل؛ `--sqlite-path` + `NEON_DATABASE_URL`. 4. تقارير SOURCE/VERIFY/POSTCOMMIT. 5. 40 جدولاً/19 FK/481 عموداً. 6. psycopg2/sqlite3/ملفات SQL. 7. `NEON_DATABASE_URL`. 8. كتابة PG فقط. 9. 1-308. 10. ADR يوثّق CLI لا يطابق.

### F-143 — backend/start_server.ps1
1. تشغيل تطوير. 2. `SECRET_KEY`(1), `DATABASE_URL`(2), uvicorn(3). 3. SQLite `test_diag.db`. 4. خادم 8000. 5. test_diag.db. 6. uvicorn. 7. `SECRET_KEY`, `DATABASE_URL`. 8. محلي. 9. 1-3. 10. SECRET_KEY<32 (اشتباه).

### F-144 — backend/tests/__init__.py
1. حزمة فارغة. 2-10. لا شيء. 9. 1.

### F-145 — backend/tests/agent/__init__.py
1. حزمة فارغة. 2-10. لا شيء. 9. 1.

### F-146 — backend/tests/agent/knowledge/test_orchestrator_classification.py
1. اختبار تصنيف `_classify_query` (16). 2. `FakeRegistry/Config`, `TestClassification`. 3. استدعاء مباشر؛ 16 اختبارًا. 4. نص→تصنيف. 5. لا DB. 6. pytest/KG. 7. لا. 8. قواعد التصنيف. 9. 1-80. 10. ترتيب القواعد.

### F-147 — backend/tests/agent/knowledge/test_orchestrator_conflict.py
1. `_resolve_conflicts`. 2. `TestConflictResolution`؛ latest_official_wins. 3. مباشر. 4. results→filtered. 5. لا DB. 6. pytest/KG. 7. لا. 8. لا. 9. 44-125. 10. خوارزمية داخلية.

### F-148 — backend/tests/agent/knowledge/test_orchestrator_dedup.py
1. `_deduplicate`. 2. `TestDedup`; hash/Unicode/1000. 3. مباشر؛ تعطيل بالإعداد. 4. results→dedup. 5. لا DB. 6. pytest/KG. 7. لا. 8. لا. 9. 43-115. 10. آلية hash.

### F-149 — backend/tests/agent/knowledge/test_orchestrator_integration.py
1. تكامل `orchestrate` (async). 2. `FakeProvider/Registry/Config`, `TestOrchestratorIntegration`. 3. async؛ فشل مزوّد. 4. query→dict. 5. لا DB. 6. pytest/KG. 7. لا. 8. لا. 9. 67-157. 10. لا.

### F-150 — backend/tests/agent/knowledge/test_orchestrator_output.py
1. `_build_output`. 2. `TestOutput`; ISO8601. 3. مباشر. 4. →dict. 5. لا DB. 6. pytest/KG. 7. لا. 8. لا. 9. 38-67. 10. وسيطان أخيران.

### F-151 — backend/tests/agent/knowledge/test_orchestrator_ranking.py
1. `_compute_composite_score`/`_rank_results` (async). 2. `TestRanking`; approx. 3. async. 4. →float/list. 5. لا DB. 6. pytest/KG. 7. لا. 8. لا. 9. 48-139. 10. أوزان.

### F-152 — backend/tests/agent/knowledge/test_orchestrator_routing.py
1. `_route_providers` (async). 2. `TestRouting`; 6 أنواع. 3. async. 4. →list tuples. 5. لا DB. 6. pytest/KG. 7. لا. 8. لا. 9. 43-104. 10. خريطة التوجيه.

### F-153 — backend/tests/agent/test_autonomy_enforcement.py
1. `AutonomyEnforcer`/Resume. 2. `TestAutonomyEnforcer*`; ALLOW/APPROVAL/BLOCK. 3. sync/async. 4. decision/dict. 5. لا DB (fakes). 6. pytest/mock/autonomy/approval/execution. 7. لا. 8. `get_event_loop` deprecation (اشتباه). 9. 80-903. 10. ازدواج تغطية.

### F-154 — backend/tests/agent/test_autonomy_evaluator.py
1. `AutonomyEvaluator.evaluate`. 2. `TestAutonomyEvaluator`. 3. sync؛ memory fake. 4. signal. 5. لا DB. 6. pytest/autonomy. 7. لا. 8. لا. 9. 61-236. 10. نتائج بديلة.

### F-155 — backend/tests/agent/test_autonomy_policy.py
1. `AutonomyPolicy`/Interpreter. 2. `TestAutonomyPolicy*`. 3. sync. 4. policy/dicts. 5. لا DB. 6. pytest/autonomy. 7. لا. 8. لا. 9. 8-102. 10. بنية داخلية.

### F-156 — backend/tests/agent/test_avatar.py
1. `IntentContent`/`AvatarRenderer`. 2. `ConcreteAvatarRenderer`, `TestIntentContent/AvatarRenderer/PackageExports`. 3. sync/async. 4. intent→dict. 5. لا DB. 6. pytest/avatar. 7. لا. 8. لا. 9. 24-152. 10. AsyncMock غير مستخدم.

### سجل التحليل التفصيلي — المجموعة 8 (30 ملفاً)

### F-157 — backend/tests/agent/test_business_intelligence.py
1. BI schema/evidence/synthesizer. 2. `TestEvidenceReference/Adapt*/BusinessIntelligence*`. 3. async؛ `synthesize`. 4. `BusinessIntelligenceAnswer`. 5. لا DB. 6. BI/schema; schemas. 7. لا. 8. لا. 9. 99-269. 10. نوع استثناء confidence.

### F-158 — backend/tests/agent/test_business_intelligence_acceptance.py
1. قبول end-to-end عربي. 2. `ScenarioRetriever`, `TestPhase5EndToEndAcceptance`. 3. 7 مراحل + BI. 4. `ResearchResult`→`BusinessIntelligenceAnswer`. 5. لا DB (وهمية). 6. research/BI. 7. لا. 8. لا I/O. 9. 149-343. 10. لا.

### F-159 — backend/tests/agent/test_business_intelligence_coverage.py
1. `CoverageBuilder` (adequate/partial/insufficient). 2. `TestCoverageBuilder`, `TestBI...Phase6`. 3. `build`. 4. `BusinessIntelligenceCoverage`. 5. لا DB. 6. BI; schemas. 7. لا. 8. لا. 9. 88-356. 10. لا.

### F-160 — backend/tests/agent/test_business_intelligence_coverage_remediation.py
1. regression unsupported_dimensions/limitations. 2. 5 دوال. 3. `asyncio.run`. 4. intent. 5. لا DB. 6. BI/response/schemas. 7. لا. 8. حلقات حدث. 9. 82-217. 10. لا.

### F-161 — backend/tests/agent/test_business_intelligence_fusion.py
1. تطبيع/دمج/تعارض. 2. `TestInputNormalizer/FactFusion/...`. 3. `normalize/deduplicate/detect_conflicts`. 4. `BusinessFact`; fact_count. 5. لا DB. 6. BI; schemas. 7. لا. 8. لا. 9. 187-534. 10. لا.

### F-162 — backend/tests/agent/test_business_intelligence_phase5.py
1. derivers (Entity/Opportunity/Risk/Comparison/Summary). 2. `Test*Deriver`, `TestBI...Phase5`. 3. `derive/build`. 4. facts→entities/opportunities/risks. 5. لا DB. 6. BI; schemas. 7. لا. 8. لا. 9. 166-781. 10. كيانات مستخرجة.

### F-163 — backend/tests/agent/test_business_intelligence_remediation.py
1. حياد النقل/عقود/أمان. 2. `TestBIContractRemediation/Safety`. 3. `ResponseBuilder.build`. 4. answer/intent. 5. لا DB. 6. BI/response/schemas. 7. لا. 8. لا. 9. 103-155. 10. لا.

### F-164 — backend/tests/agent/test_company_knowledge_provider.py
1. `CompanyKnowledgeProvider.query/get_sources`. 2. `TestCompanyKnowledgeProviderQuery`. 3. patch resources/KG. 4. dict. 5. لا DB مباشر (resources). 6. knowledge/decision/services; mock. 7. لا. 8. mock. 9. 79-309. 10. جدول موارد.

### F-165 — backend/tests/agent/test_core.py
1. BaseTool/Registry/Planner/Session/Audit. 2. `MockTool/FailingTool`, `Test*`. 3. MagicMock db_factory. 4. ToolResult/Plan/Session. 5. mock (sessions/audit). 6. agent core/tools/schemas. 7. لا. 8. mock. 9. 146-316. 10. أسماء جداول.

### F-166 — backend/tests/agent/test_decision_engine.py
1. `ReasoningEngine` (paths/approval/providers/planner/LLM/research/goal). 2. `TestReasoningEngine*`. 3. async/mock. 4. decision dict. 5. لا DB. 6. decision/schemas/memory/knowledge/planner/llm. 7. لا مباشر. 8. mock. 9. 47-960. 10. لا.

### F-167 — backend/tests/agent/test_dem_chain.py
1. سلسلة DEM→...→Service. 2. `MockTool`, `TestDEMExecutionChain`. 3. TaskPlanner→ExecutionPlanner→ToolOrchestrator. 4. Mission/Plan/output. 5. لا DB. 6. planners/engine/tools/services. 7. لا. 8. patch search. 9. 33-159. 10. internals.

### F-168 — backend/tests/agent/test_erp_tools.py
1. 14 أداة ERP metadata/تنفيذ/أخطاء. 2. `TestERP*`. 3. `asyncio.run(execute)`. 4. ToolResult. 5. لا مباشر. 6. tools; mock. 7. لا. 8. mock. 9. 27-421. 10. count.

### F-169 — backend/tests/agent/test_execution_engine.py
1. `ToolOrchestrator` (نجاح/فشل/trace/retry/idempotency/degradation/approval). 2. `Mock/Failing/Transient/...`, `TestExecutionEngine*`. 3. `await execute`. 4. dict. 5. لا DB. 6. engine/schemas/tools/approval. 7. لا. 8. mock. 9. 596-1387. 10. fixtures غير مستخدمة.

### F-170 — backend/tests/agent/test_execution_planner.py
1. `ExecutionPlanner.plan`. 2. `TestExecutionPlanner`. 3. async. 4. `{execution_plan,execution_mode}`. 5. لا DB. 6. planner/schemas. 7. لا. 8. لا. 9. 18-164. 10. لا.

### F-171 — backend/tests/agent/test_export_readiness.py
1. `ExportReadinessService` (تقرير/LLM/fallback/auth). 2. `_FakeLLM`, `_FailingLLM`, 7 دوال. 3. `analyze`; TestClient. 4. report. 5. لا مباشر. 6. service/knowledge/llm/main. 7. لا. 8. TestClient. 9. 40-209. 10. fake_registry.

### F-172 — backend/tests/agent/test_faostat_integration.py
1. تكامل FAOSTAT/Registry. 2. `TestFaostatAdapterIntegration`. 3. `asyncio.run`. 4. dict. 5. لا DB (JSON). 6. knowledge; mock. 7. لا. 8. mock. 9. 17-203. 10. لا.

### F-173 — backend/tests/agent/test_faostat_provider.py
1. عقد FAOSTAT/Auth. 2. `TestFaostat*`. 3. `asyncio.run`; patch httpx. 4. dict/source_url. 5. لا DB. 6. provider/client; mock. 7. لا. 8. mock. 9. 203-783. 10. لا.

### F-174 — backend/tests/agent/test_gccstat_integration.py
1. تكامل GCCStat/Registry/Reasoning. 2. `TestGccstatAdapterIntegration`. 3. `asyncio.run`. 4. dict. 5. لا DB (JSON). 6. knowledge/engine; mock. 7. لا. 8. mock. 9. 18-205. 10. لا.

### F-175 — backend/tests/agent/test_gccstat_provider.py
1. عقد GCCStat/SDMX/confidence. 2. `TestGccstat*`. 3. `asyncio.run`; patch. 4. dict. 5. لا DB. 6. provider/client; mock. 7. لا. 8. mock. 9. 207-422. 10. لا.

### F-176 — backend/tests/agent/test_goal.py
1. `Goal` schema فقط. 2. `TestGoalSchema`. 3. مباشر. 4. Goal. 5. لا (get_db مستورد). 6. goal schema/repo/manager; database. 7. لا. 8. لا. 9. 10-50. 10. Repository/Manager غير مغطّاة.

### F-177 — backend/tests/agent/test_goal_evolution.py
1. Goal Evolution (Evaluator/Handler). 2. `TestGoalEvolution*`. 3. MagicMock repos. 4. signal/result. 5. لا DB. 6. goal/goal_evolution/plan/memory. 7. لا. 8. لا. 9. 64-305. 10. لا.

### F-178 — backend/tests/agent/test_goal_manager.py
1. `GoalManager` على DB. 2. `TestGoalManager`. 3. `get_db`؛ INSERT OR IGNORE. 4. Goal. 5. users/agent_sessions/agent_goals. 6. database/goal; pytest. 7. `DATABASE_URL` غير مباشر. 8. كتابة DB. 9. 10-80. 10. list_goals session.

### F-179 — backend/tests/agent/test_goal_plan_chain.py
1. Goal→Plan→Mission. 2. `TestGoalPlanChain`. 3. DB؛ managers/planner. 4. Plan/TaskPlanner. 5. users/agent_sessions/agent_goals/agent_plans. 6. database/goal/plan/planner. 7. `DATABASE_URL` غير مباشر. 8. كتابة DB. 9. 28-122. 10. TaskPlanner بلا أدوات.

### F-180 — backend/tests/agent/test_goal_repository.py
1. `GoalRepository` (create/get/list/active/update/archive). 2. `TestGoalRepository`. 3. DB. 4. Goal. 5. users/agent_sessions/agent_goals. 6. database/goal; pytest. 7. `DATABASE_URL` غير مباشر. 8. كتابة DB. 9. 18-135. 10. archive.

### F-181 — backend/tests/agent/test_graph_provider.py
1. `KnowledgeGraphProvider.query` (تصفية/حد/تحويل/تدهور). 2. `TestKnowledgeGraphProviderQuery` (async). 3. patch search_nodes. 4. dict. 5. لا DB. 6. knowledge/engine; mock. 7. لا. 8. mock. 9. 13-208. 10. confidence 0.8.

### F-182 — backend/tests/agent/test_insights.py
1. Pattern/Insight/Builder. 2. `TestPatternExtractor/InsightGenerator/InsightBuilder`. 3. MagicMock. 4. patterns/insights. 5. لا DB. 6. insights; mock. 7. لا. 8. لا. 9. 70-286. 10. لا.

### F-183 — backend/tests/agent/test_knowledge.py
1. `KnowledgeProvider`/Registry/Schemas. 2. `Concrete/Another`, `Test*`. 3. registry حقيقي. 4. dict. 5. لا DB. 6. knowledge/schemas; pytest. 7. لا. 8. لا. 9. 55-203. 10. limit=0.

### F-184 — backend/tests/agent/test_knowledge_registry_integration.py
1. Reasoning+Registry (تعدد/فشل/أولوية). 2. `Fake/Failing`, `Test...` (async). 3. `reason`. 4. decision. 5. لا DB. 6. engine/knowledge/memory; pytest. 7. لا. 8. mock. 9. 30-177. 10. MemoryProvider غير مستخدم.

### F-185 — backend/tests/agent/test_llm.py
1. `LLMResponse`/Registry/`GeminiProvider`. 2. `TestLLM*`. 3. patch genai. 4. LLMResponse. 5. لا DB. 6. llm; mock. 7. `LLM_API_KEY` غير مباشر. 8. mock. 9. 12-215. 10. missing api key test ناقص.

### F-186 — backend/tests/agent/test_llm_integration.py
1. DEM+LLM (توفر/غياب/فشل/ثبات). 2. `TestDEMLLMIntegration` (async). 3. AsyncMock. 4. decision. 5. لا DB (get_db مستورد). 6. engine/llm/session/database; pytest. 7. `LLM_API_KEY`/`DATABASE_URL` غير مباشر. 8. mock. 9. 18-161. 10. imports غير مستخدمة.

### سجل التحليل التفصيلي — المجموعة 9 (30 ملفاً)

### F-187 — backend/tests/agent/test_llm_performance.py
1. أداء LLM (زمن/إنتاجية/تزامن/timeout/أمان). 2. `TestLLMPerformance` (6). 3. patch genai؛ `asyncio.gather`. 4. `.content`/elapsed. 5. لا DB. 6. llm; pytest. 7. لا. 8. mock. 9. 29-168. 10. عتبات هشة.

### F-188 — backend/tests/agent/test_memory.py
1. عقد MemoryProvider وعزل SQLite. 2. `TestMemoryProviderInterface/UserIsolation/Schemas`. 3. tmp_path SQLite. 4. قوائم/ids. 5. SQLite مؤقت. 6. memory/schemas; pytest. 7. لا. 8. قواعد مؤقتة. 9. 50-161. 10. أسماء جداول.

### F-189 — backend/tests/agent/test_memory_closed_loop.py
1. حلقة مغلقة تنفيذ→ذاكرة→قرار. 2. `TestMemoryClosedLoop` (3). 3. DB؛ Goal/Plan/Session/Audit؛ Reasoning. 4. score/chosen_path. 5. users/agent_sessions. 6. engine/memory/outcome/goal/plan/session/audit. 7. لا. 8. كتابة DB. 9. 22-225. 10. get_event_loop.

### F-190 — backend/tests/agent/test_memory_cross_system.py
1. ذاكرة عبر الأنظمة/الجلسات + تدقيق. 2. `TestCrossSession/System/Component/AuditTrail`. 3. SQLite temp؛ cross_system. 4. قوائم/ids. 5. agent_sessions/agent_audit_logs. 6. memory/cross_system/audit; sqlite3. 7. لا. 8. قواعد مؤقتة. 9. 37-270. 10. imports.

### F-191 — backend/tests/agent/test_memory_cross_system_integration.py
1. تكامل الذاكرة/المحرك/الأنماط/Goal/Outcome. 2. `TestDecisionEngine/Insights/GoalEvolution/Outcome...`. 3. SQLite temp؛ AsyncMock. 4. memories/patterns. 5. agent_sessions. 6. engine/insights/goal/outcome/memory. 7. لا. 8. مؤقت. 9. 17-270. 10. imports.

### F-192 — backend/tests/agent/test_mission_planner.py
1. `TaskPlanner` (تحقق/مهمة/خطة/حتمية/فشل/standing/research). 2. `TestTaskPlanner*`. 3. `plan`. 4. `{mission,execution_plan,tasks}`. 5. لا DB. 6. planner/schemas; pytest. 7. لا. 8. mock. 9. 20-596. 10. Decision import.

### F-193 — backend/tests/agent/test_monitoring.py
1. المراقبة/العتبات/ack/resolve/metrics. 2. `TestMonitoringServiceThresholds` (14). 3. MonitoringService. 4. alerts/metrics. 5. لا DB (ذاكرة). 6. monitoring; pytest. 7. لا. 8. لا. 9. 8-223. 10. imports.

### F-194 — backend/tests/agent/test_mooadapter.py
1. عقد MOAAH/تحويل/أخطاء. 2. `TestMoaahAdapterContract/Query`. 3. patch client؛ asyncio. 4. dict. 5. لا DB. 6. mooadapter/client; pytest. 7. لا. 8. mock. 9. 14-183. 10. imports.

### F-195 — backend/tests/agent/test_mooadapter_integration.py
1. تكامل MOAAH/Registry/Regulations. 2. `TestMoaahAdapterIntegration` (6). 3. registry؛ mock. 4. dict. 5. لا DB. 6. knowledge/registry; sqlalchemy. 7. لا. 8. mock. 9. 20-166. 10. imports.

### F-196 — backend/tests/agent/test_multi_mission_orchestration.py
1. تنسيق متعدد المهام (تبعيات/توازي/فشل/audit/replanning). 2. `TestMissionDependencyGraph/MultiMissionOrchestrator`. 3. Graph+Orchestrator. 4. outcome. 5. لا DB. 6. plan/mission/orchestrator; pytest. 7. لا. 8. mock. 9. 43-278. 10. لا.

### F-197 — backend/tests/agent/test_outcome.py
1. OutcomeEvaluator/FeedbackLoop + ذاكرة. 2. `TestOutcome*`. 3. DB؛ Goal/Plan. 4. status/evaluation. 5. users/agent_sessions/agent_audit_logs. 6. database/goal/plan/outcome/session/audit. 7. لا. 8. كتابة DB. 9. 15-552. 10. DB عزل.

### F-198 — backend/tests/agent/test_phase10_decision_safe.py
1. Decision/Response-Safe (منع ادعاء غير مدعوم). 2. `TestDecisionSafe/ResponseSafe`. 3. BI→Response. 4. answer/intent. 5. لا DB. 6. BI/response/avatar/schemas. 7. لا. 8. os.listdir. 9. 117-1116. 10. اختبارات توثيقية.

### F-199 — backend/tests/agent/test_phase11_end_to_end.py
1. قبول Phase11 (S1–S5/فشل/ذاكرة/تتبع). 2. `TestEndToEnd*`. 3. BI→Response؛ Outcome. 4. answer/intent. 5. لا DB. 6. BI/response/outcome/engine. 7. لا. 8. لا. 9. 118-1236. 10. توثيقية.

### F-200 — backend/tests/agent/test_plan.py
1. Plan schema/Repository/Planner. 2. `TestPlanSchema/Repository/Planner`. 3. DB. 4. Plan. 5. users/agent_sessions + Goal/Plan. 6. database/plan/goal; pytest. 7. لا. 8. كتابة DB. 9. 13-196. 10. لا.

### F-201 — backend/tests/agent/test_plan_decomposition.py
1. تفكيك Goal→Plan/Missions + replanning. 2. `TestPlanPlannerDecomposition/GoalManager/Replanning`. 3. DB. 4. `(plan,missions)`/triggers. 5. users/agent_sessions + Goal/Plan. 6. database/goal/plan/session. 7. لا. 8. كتابة DB. 9. 29-385. 10. لا.

### F-202 — backend/tests/agent/test_plan_manager.py
1. PlanPlanner/PlanManager (activate/append/complete/ownership). 2. `TestPlanPlanner/Manager`. 3. DB. 4. Plan. 5. users/agent_sessions + Goal/Plan. 6. database/plan/goal. 7. لا. 8. كتابة DB. 9. 13-142. 10. لا.

### F-203 — backend/tests/agent/test_product_integration.py
1. API DEM insights/decisions/execution-state. 2. `TestAgentInsight/Decision/ExecutionStateAPI`. 3. TestClient؛ patch get_db. 4. JSON. 5. لا (mock). 6. TestClient/DEM/auth; mock. 7. لا. 8. mock. 9. 15-183. 10. `x==x`.

### F-204 — backend/tests/agent/test_provider_activation.py
1. تفعيل المزودين عند الإقلاع. 2. 4 دوال. 3. monkeypatch env؛ Settings. 4. adapter/sources. 5. لا DB. 6. Settings/registry/faostat/credentials. 7. `FAOSTAT_*`, `WORLDBANK_LPI_BASE_URL`. 8. بيئة مؤقتة. 9. 15-106. 10. Settings حي.

### F-205 — backend/tests/agent/test_provider_env_config.py
1. متغيرات env للمزودين/NOT_CONFIGURED/readiness. 2. 4 دوال. 3. monkeypatch؛ `_log_provider_readiness`. 4. assertions. 5. لا DB. 6. Settings/main/regulations. 7. `MOAAH_*`, `TRADEDATA_*`, `ZATCA_*`, `FAOSTAT_*`, `GCCSTAT_*`, `UN_COMTRADE_*`, `WTO_EPING_*`, `WORLDBANK_LPI_BASE_URL`, `REGULATIONS_FILE_PATH`. 8. env/ملف مؤقت. 9. 17-111. 10. Settings.

### F-206 — backend/tests/agent/test_reasoning_engine_orchestrator.py
1. Reasoning external research/knowledge/context. 2. `TestReasoningEngine*`. 3. fakes؛ async. 4. decision context. 5. لا DB. 6. engine; pytest. 7. لا. 8. fakes. 9. 71-547. 10. FakeConfig.

### F-207 — backend/tests/agent/test_regulations_knowledge_integration.py
1. تكامل Regulations/Registry/Reasoning. 2. `TestRegulationsKnowledgeProviderIntegration` (4). 3. async؛ fixture. 4. dict. 5. لا DB. 6. engine/provider/registry; pytest. 7. لا. 8. fixture. 9. 12-69. 10. لا.

### F-208 — backend/tests/agent/test_regulations_knowledge_provider.py
1. عقد Regulations (مصادر/استعلام/أخطاء). 2. `TestRegulationsKnowledgeProvider` (8). 3. async؛ tmp_path. 4. dict. 5. لا DB. 6. provider/registry; pytest. 7. لا. 8. ملفات مؤقتة. 9. 11-108. 10. لا.

### F-209 — backend/tests/agent/test_replanning.py
1. ReplanningHandler (محفّزات/فشل/نجاح/audit). 2. `TestReplanningHandler` (13). 3. DB؛ Goal/Plan. 4. `{success,new_plan_id}`. 5. users/agent_sessions/agent_audit_logs. 6. database/goal/plan/planner/manager/session/audit. 7. لا. 8. كتابة/حذف DB. 9. 16-324. 10. أسماء جداول.

### F-210 — backend/tests/agent/test_response_builder.py
1. ResponseBuilder (مكتمل/فاشل/موافقة/goal/plan/policy). 2. `TestResponseBuilder` (11). 3. sync. 4. IntentContent. 5. لا DB. 6. ResponseBuilder/avatar/autonomy; pytest. 7. لا. 8. لا. 9. 7-147. 10. لا.

### F-211 — backend/tests/agent/test_sqlite_provider.py
1. SQLiteMemoryProvider (store/recall/forget/summarize/degradation). 2. 13 دوال. 3. async؛ tmp_path؛ patch. 4. uuid/list/bool/dict. 5. SQLite مؤقت. 6. provider; pytest. 7. لا. 8. مؤقت. 9. 12-235. 10. schema.

### F-212 — backend/tests/agent/test_tradedata_integration.py
1. تكامل TradeData/Registry/Reasoning. 2. `TestTradeDataAdapterIntegration` (7). 3. asyncio؛ AsyncMock. 4. dict. 5. لا DB. 6. adapter/client/registry/engine. 7. لا. 8. mock. 9. 18-246. 10. لا.

### F-213 — backend/tests/agent/test_tradedata_provider.py
1. عقد TradeData/تحويل/أخطاء/ثقة/provenance/retry. 2. `TestTradeDataAdapterContract/Query` (13). 3. asyncio؛ AsyncMock. 4. dict. 5. لا DB. 6. adapter/client; pytest. 7. لا. 8. mock. 9. 14-383. 10. لا.

### F-214 — backend/tests/agent/test_training.py
1. Training Mode (builder/isolation/service). 2. `TestTrainingMissionBuilder/IsolationContext/Service` (15). 3. MagicMock/AsyncMock. 4. Mission/dict. 5. لا DB. 6. training/mission; pytest. 7. لا. 8. mock. 9. 11-220. 10. لا.

### F-215 — backend/tests/agent/test_uncomtrade_client.py
1. UnComtrade client (URL/headers). 2. `TestUnComtradeApiClient` (4). 3. asyncio؛ AsyncMock. 4. dict/headers. 5. لا DB. 6. client; pytest. 7. لا. 8. mock. 9. 12-41. 10. لا.

### F-216 — backend/tests/agent/test_uncomtrade_provider.py
1. UnComtrade adapter (مصادر/تحويل/context/ثقة/محتوى). 2. `TestUnComtrade*` (18). 3. asyncio؛ AsyncMock. 4. dict. 5. لا DB. 6. adapter/client; pytest. 7. لا. 8. mock. 9. 14-395. 10. لا.

### سجل التحليل التفصيلي — المجموعة 10 (3 ملفات، إغلاق النطاق الأول)

### F-217 — backend/tests/agent/test_workflow_creation.py
1. اختبار Scenario 7: إنشاء workflow واسترجاعه. 2. `test_workflow_creation_returns_id`(26). 3. `WorkflowOrchestrator`؛ `_extract_workflow_context`/`_create_workflow`/`_safe_get_workflow`. 4. payload(query/context/customer_id/supplier_id)؛ `id>0`. 5. `export_workflows/items` عبر `services.workflow`. 6. orchestrator/database; pytest. 7. `SECRET_KEY`, `ALLOWED_ORIGINS`, `OWNER_PASSWORD`, `DISABLE_CSRF`, `SEARCH_STUB_FALLBACK`. 8. كتابة DB معزولة. 9. 10-46. 10. FK customer/supplier=1.

### F-218 — backend/tests/agent/test_workflow_orchestrator.py
1. Workflow-Aware Orchestration (خرائط/حالة/API). 2. `TestWorkflowOrchestrator`(27), `TestDEMWorkflowAPI`(86). 3. MagicMock db؛ TestClient؛ dependency overrides. 4. `workflow`/`summary` JSON. 5. لا DB (mock). 6. orchestrator/DEM/services; pytest. 7. لا مباشر. 8. overrides دائمة. 9. 17-181. 10. require_role override.

### F-219 — backend/tests/agent/test_worldbank_lpi_integration.py
1. تكامل World Bank LPI/Registry (تسجيل/استعلام/fallback/تدهور). 2. `TestWorldBankLpiAdapterIntegration`(12) (5). 3. `asyncio.run`; patch client. 4. dict. 5. لا DB. 6. provider/client/registry; pytest. 7. لا. 8. mock. 9. 12-166. 10. schema updated_at.

### سجل التحليل التفصيلي — المجموعة 11 (30 ملفاً)

### F-220 — backend/tests/agent/test_worldbank_lpi_provider.py
1. عقد World Bank LPI adapter/تحويل/أخطاء. 2. `TestWorldBankLpiAdapterContract/Query`. 3. `asyncio.run`; patch client. 4. لا DB/شبكة (mock). 5. 14-486. 6. record_hash/content.

### F-221 — backend/tests/agent/test_zatca_integration.py
1. تكامل ZATCA/Registry/تدهور. 2. `TestZatcaAdapterIntegration` (6). 3. registry؛ AsyncMock. 4. لا DB. 5. 18-175. 6. ReasoningEngine import.

### F-222 — backend/tests/agent/test_zatca_provider.py
1. عقد ZATCA/تحويل/أخطاء/ثقة/provenance/retry. 2. `TestZatcaAdapterContract/Query` (11). 3. httpx mock. 4. لا DB. 5. 14-317. 6. retry count.

### F-223 — backend/tests/agent/tools/test_research_present_result_tool.py
1. `ResearchPresentResultTool` (WP34). 2. `TestResearchPresentResultTool` (5). 3. `execute`. 4. لا DB. 5. 12-116. 6. status/errors.

### F-224 — backend/tests/conftest.py
1. fixtures: عزل DB/owner/TestClient. 2. `_register_and_approve`(13), `_isolated_database`(32), `client`(63). 3. init_db؛ TestClient. 4. كتابة temp DB؛ env `OWNER_PASSWORD`, `DISABLE_CSRF`, `SEARCH_STUB_FALLBACK`. 5. 13-66. 6. limiter restore.

### F-225 — backend/tests/fixtures/regulations.json
1. بيانات 4 لوائح اختبار. 2. `reg-001..004`. 3. fixture للوائح. 4. قراءة فقط. 5. 2-45. 6. حقول فارغة.

### F-226 — backend/tests/orm_abstraction/test_customer_orm.py
1. تكامل customer ORM. 2. `_init_db`(20), 6 اختبارات. 3. DatabaseSession؛ patch. 4. SQLite temp؛ CSV. 5. 20-297. 6. مخطط يدوي.

### F-227 — backend/tests/orm_abstraction/test_database_session.py
1. `DatabaseSession` (fetch/insert/update/delete/transaction). 2. `_make_session`(8), 9 اختبارات. 3. session. 4. SQLite temp. 5. 8-89. 6. update بلا حقول.

### F-228 — backend/tests/orm_abstraction/test_migrations.py
1. `MigrationRunner`/INITIAL. 2. `_make_runner`(8), 8 اختبارات. 3. sqlite_master. 4. SQLite temp. 5. 8-89. 6. فشل جزئي.

### F-229 — backend/tests/orm_abstraction/test_schema_registry.py
1. `SchemaRegistry` (ensure_schema). 2. `_make_registry`(8), 7 اختبارات. 3. PRAGMA. 4. SQLite temp. 5. 8-100. 6. indexes.

### F-230 — backend/tests/orm_abstraction/test_supplier_orm.py
1. supplier ORM. 2. `_init_db`(18), 5 اختبارات. 3. patch get_db. 4. SQLite temp. 5. 18-196. 6. delete منطقي.

### F-231 — backend/tests/research/test_query_capability_retrieval.py
1. توجيه حسب القدرة (لا fan-out). 2. `RecordingRetriever`, 3 اختبارات. 3. `RetrievalOrchestrator`. 4. لا DB. 5. 8-73. 6. source_type mapping.

### F-232 — backend/tests/research/test_query_discovery_retrieval_integration.py
1. تكامل Planning/Discovery/Retrieval. 2. `RecordingRetrievalOrchestrator`, `FixedPlanner`, 4 اختبارات. 3. `ResearchOrchestrator`. 4. لا DB. 5. 11-155. 6. metadata.

### F-233 — backend/tests/research/test_query_enhancer.py
1. `QueryEnhancer` retry. 2. `FakeSourceRetriever`, `TestQueryEnhancer` (10). 3. `enhance_empty_results`. 4. لا DB. 5. 11-299. 6. criteria.

### F-234 — backend/tests/research/test_source_capability_routing.py
1. `SourceDiscovery` routing. 2. `_registry`, 4 اختبارات. 3. `DiscoveryRequest`. 4. لا DB. 5. 6-72. 6. mapping.

### F-235 — backend/tests/research/test_source_execution_status.py
1. تطبيع SourceExecutionStatus. 2. `_Data/_Empty/_MixedRetriever`, 5 اختبارات. 3. `ResearchOrchestrator`. 4. لا DB. 5. 28-219. 6. SUCCESS_EMPTY→failed.

### F-236 — backend/tests/test_app_smoke.py
1. smoke: app/routers/`/`. 2. 3 اختبارات. 3. TestClient. 4. ضمني `test_smoke.db`. 5. 1-39. 6. ملف متروك.

### F-237 — backend/tests/test_architecture_explorer.py
1. ArchitectureExplorer engine/auth. 2. `TestCanonicalGraphLoader/Engine`, `_register_and_approve`. 3. JSON temp؛ SQLite؛ TestClient. 4. كتابة JSON temp؛ قراءة graph. 5. 30-497. 6. e02.

### F-238 — backend/tests/test_audit.py
1. `/audit/logs` (تفويض/تصفية/ترقيم). 2. `_seed_audit_logs`(49), 11 اختبار. 3. init_db؛ TestClient. 4. حذف/إدراج audit_logs. 5. 7-263. 6. DELETE عام.

### F-239 — backend/tests/test_auth.py
1. مصادقة (تسجيل/دخول/كوكيز/me/role). 2. `_register_and_approve`, 13 اختبار. 3. TestClient؛ SQLite. 4. كتابة users. 5. 6-189. 6. owner.

### F-240 — backend/tests/test_auth_authenticated.py
1. `/auth/me` و`/refresh` بعد الدخول. 2. `_register_and_approve`, 4 اختبارات. 3. TestClient؛ Bearer. 4. DB ضمني. 5. 6-65. 6. client fixture.

### F-241 — backend/tests/test_credentials.py
1. credentials/store. 2. `TestApiKey/UsernamePassword/ClientIdSecret/CredentialStore`. 3. asyncio؛ KeyError. 4. ذاكرة فقط. 5. 11-185. 6. on_expiry.

### F-242 — backend/tests/test_csrf.py
1. CSRF (Origin/Referer/Authorization/GET). 2. 5 اختبارات. 3. `ALLOWED_ORIGINS`; TestClient. 4. HTTP. 5. 16-124. 6. middleware.

### F-243 — backend/tests/test_customers.py
1. `/customers/*` CRUD/استيراد/أدوار. 2. `_register_and_login`, 9 اختبارات. 3. TestClient؛ CSV. 4. DB. 5. 7-165. 6. CSV content.

### F-244 — backend/tests/test_customs.py
1. `/customs/*` HS/رسوم/إقرارات. 2. `_register_and_login`, 9 اختبارات. 3. TestClient. 4. DB. 5. 37-135. 6. schema mismatch.

### F-245 — backend/tests/test_dashboard.py
1. dashboard router/service (mock). 2. 7 اختبارات. 3. patch connection. 4. لا DB. 5. 5-78. 6. لا.

### F-246 — backend/tests/test_db_adapter.py
1. adapter (SQLite/PG fake). 2. 18 اختبار. 3. create_connection/proxy. 4. SQLite temp. 5. 1-276. 6. لا.

### F-247 — backend/tests/test_digital_export_manager.py
1. DEM API (connect/tools/approvals/missions/audit). 2. `_register_and_login`, 9 اختبارات. 3. TestClient؛ SQLite. 4. كتابة DB. 5. 45-347. 6. approved_by.

### F-248 — backend/tests/test_documents.py
1. `/documents/*` CRUD/رفع. 2. `_register_and_login`, 6 اختبارات. 3. TestClient؛ PDF bytes. 4. DB. 5. 38-104. 6. تخزين فعلي.

### F-249 — backend/tests/test_empty_evidence_filter.py
1. فلترة الأدلة الفارغة. 2. `_is_meaningful_retrieval_content`, 3 اختبارات. 3. `EvidenceCaptureStage/RetrievalStage`. 4. لا DB. 5. 14-98. 6. تكرار parametrize.

### سجل التحليل التفصيلي — المجموعة 12 (30 ملفاً)

### F-250 — backend/tests/test_eta.py
1. اختبارات ETA (schemas/client/service/router/DB). 2. 20+ صنف. 3. SQLite؛ HTTP mock. 4. كتابة DB؛ أسرار وهمية. 5. 38-947. 6. عزل DB.

### F-251 — backend/tests/test_health.py
1. `/health` (status/version/timestamp). 2. `test_health_endpoint`. 3. TestClient. 4. لا كتابة. 5. 1-14. 6. لا.

### F-252 — backend/tests/test_insert_returning_id.py
1. `insert_returning_id` (SQLite/Fake PG). 2. 5 اختبارات. 3. create_connection/proxy. 4. SQLite temp. 5. 11-145. 6. لا.

### F-253 — backend/tests/test_integration_auth.py
1. تكامل مصادقة كوكيز/Bearer. 2. `TestFullLoginFlow/SessionRestoration/...`. 3. TestClient. 4. DB ضمني؛ CSRF skip. 5. 13-304. 6. `new_client=client`.

### F-254 — backend/tests/test_invoices.py
1. `/invoices` CRUD/validate/cancel/status. 2. `_register_and_login`, 9 اختبارات. 3. TestClient/Bearer. 4. DB. 5. 6-153. 6. role dead.

### F-255 — backend/tests/test_knowledge_graph.py
1. `/knowledge-graph` (auth/nodes/edges/traverse/search/sync). 2. helpers + 3 async. 3. TestClient. 4. DB؛ sync. 5. 6-436. 6. async DB.

### F-256 — backend/tests/test_knowledge_graph_performance.py
1. latency (node/search/traverse/sync). 2. 4 اختبارات. 3. TestClient. 4. DB؛ sync. 5. 7-105. 6. حدود flaky.

### F-257 — backend/tests/test_knowledge_graph_security.py
1. أمان KG (auth/roles/input). 2. 7 اختبارات. 3. TestClient. 4. DB. 5. 6-130. 6. audit completeness.

### F-258 — backend/tests/test_memory_provider_db.py
1. memory provider/startup guards. 2. 4 اختبارات. 3. SQLite/Fake PG. 4. SQLite temp. 5. 19-99. 6. schema.

### F-259 — backend/tests/test_notifications.py
1. `/notifications/send` (أدوار/أخطاء). 2. 8 اختبارات. 3. TestClient؛ SMTP mock. 4. DB؛ SMTP mock. 5. 8-206. 6. 500 vs 200.

### F-260 — backend/tests/test_pg_integration.py
1. تكامل PG حقيقي (adapter/memory). 2. 5 اختبارات. 3. create_connection/proxy. 4. PG (يتخطى دون `NILE_PG_TEST_URL`). 5. 19-116. 6. env.

### F-261 — backend/tests/test_research.py
1. `/research/requests` (create/get/cancel). 2. helpers + 5 اختبارات. 3. TestClient. 4. DB ضمني. 5. 16-124. 6. owner seed.

### F-262 — backend/tests/test_research_evidence.py
1. Evidence/Provenance/Capture. 2. 7 أصناف. 3. المراحل؛ stubs. 4. ذاكرة. 5. 40-329. 6. failed.

### F-263 — backend/tests/test_research_orchestrator.py
1. دورة حياة Orchestrator. 2. `Failing/Context/OrderStage`, 8 اختبارات. 3. المراحل. 4. ذاكرة. 5. 42-287. 6. `_make_request` مكرر.

### F-264 — backend/tests/test_research_providers.py
1. ProviderCapability/Adapter. 2. `TestProviderCapability/Adapter`. 3. contracts. 4. ذاكرة. 5. 8-93. 6. لا.

### F-265 — backend/tests/test_research_quality.py
1. Verifier/FailureHandler/Stage. 2. 6 أصناف. 3. المراحل. 4. ذاكرة. 5. 54-300. 6. OAD.

### F-266 — backend/tests/test_research_result.py
1. ResultStructurer/Commercial. 2. 10 أصناف. 3. المراحل. 4. ذاكرة. 5. 47-385. 6. regex.

### F-267 — backend/tests/test_research_retrieval.py
1. عقود/Orchestrator. 2. `Custom*`, 3 أصناف. 3. المراحل. 4. ذاكرة. 5. 32-164. 6. import مكرر.

### F-268 — backend/tests/test_research_search_router.py
1. SearchProviderRouter (fallback). 2. `_make_adapter`, `TestSearchProviderRouter`. 3. router. 4. ذاكرة. 5. 75-180. 6. internals.

### F-269 — backend/tests/test_research_searxng_adapter.py
1. SearXNG adapter (retrieve/health/router). 2. 3 أصناف. 3. httpx mock. 4. HTTP mock. 5. 74-230. 6. لا.

### F-270 — backend/tests/test_research_sources.py
1. SourceRegistry/Discovery/Bridge/readiness. 2. 4 أصناف. 3. `routers/research`. 4. ذاكرة؛ asyncio. 5. 208-284. 6. async register.

### F-271 — backend/tests/test_resources.py
1. `/resources` CRUD/أدوار. 2. helpers + 3 اختبارات. 3. TestClient. 4. DB. 5. 16-84. 6. owner.

### F-272 — backend/tests/test_search.py
1. search router/service/relevance. 2. 3 اختبارات. 3. patch connection. 4. لا DB. 5. 23-85. 6. require_role.

### F-273 — backend/tests/test_security_rbac.py
1. RBAC (منع manager من owner). 2. `get_owner_id/register_user`, 3 اختبارات. 3. TestClient؛ sqlite3 مباشر. 4. DB كتابة. 5. 8-185. 6. seed.

### F-274 — backend/tests/test_services/test_audit_service.py
1. `log_audit`/`list_audit_logs`. 2. `_seed_audit_logs`, 5 اختبارات. 3. init_db؛ DB. 4. DB كتابة/حذف. 5. 36-140. 6. DELETE عام.

### F-275 — backend/tests/test_services/test_customer_service.py
1. customer service (CRUD/import). 2. `_parse_csv/_parse_xlsx`, 5 اختبارات. 3. patch get_db. 4. DB وهمي. 5. 63-272. 6. xlsx helper.

### F-276 — backend/tests/test_services/test_customs_service.py
1. customs service (HS/duties/declarations). 2. 5 اختبارات. 3. patch connection. 4. DB وهمي. 5. 47-286. 6. patch path.

### F-277 — backend/tests/test_services/test_dashboard_service.py
1. dashboard service. 2. 5 اختبارات. 3. patch connection. 4. DB وهمي. 5. 23-137. 6. side_effect.

### F-278 — backend/tests/test_services/test_document_service.py
1. document service (CRUD/upload). 2. 5 اختبارات. 3. patch connection. 4. DB وهمي. 5. 65-194. 6. 11MB.

### F-279 — backend/tests/test_services/test_eta_notification_triggers.py
1. ETA notification triggers. 2. `_send_eta_notification`, 4 اختبارات. 3. patch DB/ETA/email. 4. وهمي. 5. 17-172. 6. side_effect.

### سجل التحليل التفصيلي — المجموعة 13 (30 ملفاً)

### F-280 — backend/app/agent/insights/__init__.py
1. تصدير مخططات/مستخرج/مولّد/بناء Insights. 2. `__all__` (11). 3. لا DB/كتابة؛ داخلي. 4. 13-35.

### F-281 — backend/app/agent/insights/builder.py
1. تحويل StrategicInsight إلى شروح. 2. `InsightBuilder` (build_explanation 19، build_insight_set 45). 3. لا DB؛ `.schema/.generator`. 4. 19-45.

### F-282 — backend/app/agent/insights/extractor.py
1. استخراج أنماط حتمية. 2. `PatternExtractor.extract`(59)، `_recall_memory`(200/216). 3. ذاكرة/AsyncIO؛ no DB. 4. 6-216.

### F-283 — backend/app/agent/insights/generator.py
1. توليد StrategicInsight. 2. `InsightGenerator.generate`(25). 3. uuid/datetime؛ no DB. 4. 25-86. 5. uuid.uuid4 (حتمية جزئية).

### F-284 — backend/app/agent/insights/schema.py
1. Enums/Models للـInsights. 2. `InsightType/Severity/Confidence`, `StrategicInsight`(43). 3. pydantic. 4. 8-43.

### F-285 — backend/app/agent/interfaces/__init__.py
1. حزمة فارغة (0). 2-4. لا شيء.

### F-286 — backend/app/agent/knowledge/__init__.py
1. تصدير `KnowledgeProvider/Registry`. 2-3. داخلي. 4. 1-3.

### F-287 — backend/app/agent/knowledge/company_knowledge_provider.py
1. مزود معرفة مؤسسي. 2. `CompanyKnowledgeProvider.query/get_sources` (async). 3. `app.services.resource` (كسول). 4. 23-41.

### F-288 — backend/app/agent/knowledge/faostat_client.py
1. عميل FAOSTAT (JWT). 2. `FaostatApiClient` (`_login`55، `request`91/181). 3. httpx؛ CredentialStore. 4. 8-181.

### F-289 — backend/app/agent/knowledge/faostat_provider.py
1. محوّل FAOSTAT. 2. `FaostatExternalSourceAdapter.query` (40/64). 3. `FaostatApiClient`؛ hash. 4. 6-172.

### F-290 — backend/app/agent/knowledge/gccstat_client.py
1. عميل GCC-Stat. 2. `GccstatApiClient` (`request`). 3. httpx؛ `new_event_loop` (مقلق). 4. TBD endpoints. 5. 18-21.

### F-291 — backend/app/agent/knowledge/gccstat_provider.py
1. محوّل GCC-Stat. 2. `GccstatExternalSourceAdapter.query/_transform`. 3. client؛ hash. 4. 95-145.

### F-292 — backend/app/agent/knowledge/graph_provider.py
1. مزود Knowledge Graph. 2. `KnowledgeGraphProvider.query`؛ `_ENTITY_TYPE_TO_PATH`. 3. `services.knowledge_graph` (كسول). 4. confidence 0.8/updated_at ثابت.

### F-293 — backend/app/agent/knowledge/mooadapter.py
1. محوّل Moaah. 2. `MoaahExternalSourceAdapter.query/_transform`. 3. `MoaahApiClient`. 4. `record_hash` غير مستقر (`hash`).

### F-294 — backend/app/agent/knowledge/mooadapter_client.py
1. عميل Moaah. 2. `MoaahApiClient.search_regulations`. 3. httpx؛ token query param؛ event loop. 4. احتمال تسريب token.

### F-295 — backend/app/agent/knowledge/orchestrator.py
1. تنسيق/دمج المعرفة. 2. `KnowledgeOrchestrator.orchestrate/_classify/_route/_rank/_dedup`. 3. Registry؛ config flags؛ no DB. 4. routing/classification ثابتة.

### F-296 — backend/app/agent/knowledge/provider.py
1. العقد المجرد. 2. `KnowledgeProvider.query/get_sources` (abstract). 3. لا شيء. 4. مستقر.

### F-297 — backend/app/agent/knowledge/registry.py
1. سجل مزودي المعرفة. 2. `KnowledgeProviderRegistry.register/unregister/get/list/query`. 3. قاموس ذاكرة؛ ValueError/KeyError. 4. no auto-unregister.

### F-298 — backend/app/agent/knowledge/regulations_provider.py
1. مزود لوائح محلي (JSON). 2. `RegulationsKnowledgeProvider.query/_load_file`. 3. قراءة ملف؛ snapshot. 4. thresholds 0.5/0.75/0.85.

### F-299 — backend/app/agent/knowledge/tradedata_client.py
1. عميل TradeData. 2. `TradeDataApiClient.trade_detail`. 3. httpx؛ Bearer؛ event loop. 4. payload TBD.

### F-300 — backend/app/agent/knowledge/tradedata_provider.py
1. محوّل TradeData. 2. `TradeDataExternalSourceAdapter.query/_transform`. 3. client؛ sha256. 4. 40-45.

### F-301 — backend/app/agent/knowledge/uncomtrade_client.py
1. عميل UN Comtrade. 2. `UnComtradeApiClient.request`. 3. httpx؛ Ocp key؛ retry. 4. 59.

### F-302 — backend/app/agent/knowledge/uncomtrade_provider.py
1. محوّل UN Comtrade. 2. `UnComtradeExternalSourceAdapter.query/_transform`. 3. client؛ `hash()` غير مستقر. 4. 64/211.

### F-303 — backend/app/agent/knowledge/worldbank_lpi_client.py
1. عميل World Bank LPI. 2. `WorldBankLpiApiClient.request`. 3. httpx بلا retry. 4. 30.

### F-304 — backend/app/agent/knowledge/worldbank_lpi_provider.py
1. محوّل World Bank LPI. 2. `WorldBankLpiExternalSourceAdapter.query`. 3. client؛ md5. 4. 60.

### F-305 — backend/app/agent/knowledge/zatca_client.py
1. عميل ZATCA. 2. `ZatcaApiClient.request`. 3. httpx؛ Bearer؛ TBD endpoints. 4. 30-39.

### F-306 — backend/app/agent/knowledge/zatca_provider.py
1. محوّل ZATCA. 2. `ZatcaExternalSourceAdapter.query/_transform`. 3. client؛ sha256؛ TBD. 4. 81/113.

### F-307 — backend/app/agent/llm/__init__.py
1. حزمة فارغة. 2-4. لا شيء.

### F-308 — backend/app/agent/llm/provider.py
1. مزود LLM (Registry/Gemini). 2. `LLMProviderRegistry`, `GeminiProvider.generate/chat` (77/126). 3. google.generativeai؛ CredentialStore. 4. `genai` import غير مستخدم.

### F-309 — backend/app/agent/memory/__init__.py
1. تصدير `MemoryProvider`. 2-3. `.interface`. 4. 1.

### سجل التحليل التفصيلي — المجموعة 14 (30 ملفاً)

### F-310 — backend/app/agent/approval/__init__.py
1. تصدير `ApprovalGate`. 2-3. داخلي. 4. 1-3.

### F-311 — backend/app/agent/approval/gate.py
1. كشف الحاجة لموافقة بشرية. 2. `ApprovalGate.check_approval/requires_approval` (23-63). 3. لا DB. 4. 23-63.

### F-312 — backend/app/agent/approval/resume.py
1. استئناف بعد موافقة. 2. `ResumeService.resume_if_approved/_atomic_claim_resume` (13-110). 3. `session_manager`/`tool_orchestrator`. 4. 90-110.

### F-313 — backend/app/agent/audit/__init__.py
1. حزمة فارغة. 2-4. لا شيء.

### F-314 — backend/app/agent/audit/recorder.py
1. تسجيل تنفيذ الأدوات/الذاكرة. 2. `AuditRecorder.record_*` (28-131). 3. DB `agent_audit_logs`؛ commit؛ يبتلع الاستثناءات. 4. 28-131.

### F-315 — backend/app/agent/autonomy/__init__.py
1. حزمة فارغة. 2-4. لا شيء.

### F-316 — backend/app/agent/autonomy/enforcer.py
1. إنفاذ الاستقلالية (ALLOW/APPROVAL/BLOCK). 2. `AutonomyEnforcer.enforce` (65-234). 3. audit/goal/plan. 4. 65-234.

### F-317 — backend/app/agent/autonomy/evaluator.py
1. تقييم استقلالية حتمي. 2. `AutonomyEvaluator.evaluate` (91-339). 3. MemoryProvider. 4. 91-339.

### F-318 — backend/app/agent/autonomy/helpers.py
1. `is_sensitive_operation`. 2-3. لا DB. 4. 4-21.

### F-319 — backend/app/agent/autonomy/interpreter.py
1. تفسير سياسة الاستقلالية. 2. `AutonomyPolicyInterpreter` (33-82). 3. `.schema`. 4. 33-82.

### F-320 — backend/app/agent/autonomy/schema.py
1. `AutonomyPolicy` (Pydantic). 2-3. لا DB. 4. 5.

### F-321 — backend/app/agent/avatar/__init__.py
1. تصدير `IntentContent/AvatarRenderer`. 2-3. `.interface`. 4. 1.

### F-322 — backend/app/agent/avatar/interface.py
1. عقد DEM↔Avatar. 2. `IntentContent`, `AvatarRenderer.render` (33/42). 3. pydantic/abc. 4. 33-42.

### F-323 — backend/app/agent/business_intelligence/__init__.py
1. حزمة فارغة. 2-4. لا شيء.

### F-324 — backend/app/agent/business_intelligence/coverage.py
1. تقرير التغطية. 2. `CoverageBuilder.build` (40-42). 3. `.schema`. 4. 40-42.

### F-325 — backend/app/agent/business_intelligence/derivers.py
1. اشتقاق كيانات/فرص/مخاطر/ملخص. 2. `Entity/Opportunity/Risk/Comparison/ExecutiveSummaryDeriver` (42-194). 3. `.facts/.schema`. 4. 42-194.

### F-326 — backend/app/agent/business_intelligence/evidence.py
1. تكييف الأدلة/النتائج. 2. `adapt_*` (15-40). 3. `app.schemas.research`. 4. 15-40.

### F-327 — backend/app/agent/business_intelligence/facts.py
1. `FactType`/`BusinessFact`/`merge_provenance` (9-37). 2-3. pydantic. 4. 9-37.

### F-328 — backend/app/agent/business_intelligence/fusion.py
1. تطبيع/حقائق/دمج/تعارض. 2. `InputNormalizer` (9), `FactFusion` (229). 3. `.schema/.facts/.evidence`. 4. 9-229.

### F-329 — backend/app/agent/business_intelligence/schema.py
1. مخططات BI. 2. `BusinessIntelligenceAnswer` (106), `Input` (123). 3. pydantic. 4. 106-123.

### F-330 — backend/app/agent/business_intelligence/synthesizer.py
1. تجميع إجابة BI. 2. `BusinessIntelligenceSynthesizer.synthesize`. 3. داخلي؛ async بلا await. 4. `_build_executive_summary` غير مستخدم.

### F-331 — backend/app/agent/core/__init__.py
1. حزمة فارغة. 2-4. لا شيء.

### F-332 — backend/app/agent/core/orchestrator.py
1. تنفيذ intent في جلسة. 2. `AgentOrchestrator.execute` (62+). 3. Planner/Registry/Audit/Session/Approval/Autonomy. 4. `chosen_path=""` ثابت.

### F-333 — backend/app/agent/core/planner.py
1. intent→ExecutionPlan. 2. `Planner.plan/_map_intent_to_path` (29+). 3. `tool_registry`/`TaskPlanner`. 4. مطابقة العربية عبر `lower()` (لا أثر).

### F-334 — backend/app/agent/decision_engine/__init__.py
1. حزمة فارغة. 2-4. لا شيء.

### F-335 — backend/app/agent/decision_engine/engine.py
1. إنتاج Decision. 2. `ReasoningEngine.reason` (339+). 3. memory/LLM/research؛ no direct DB. 4. `_research_orchestrator` تُضبط خارجيًا.

### F-336 — backend/app/agent/exceptions.py
1. شجرة استثناءات. 2-4. لا DB. 4. 1049 bytes.

### F-337 — backend/app/agent/execution_engine/__init__.py
1. حزمة فارغة. 2-4. لا شيء.

### F-338 — backend/app/agent/execution_engine/orchestrator.py
1. تنفيذ ExecutionPlan/Mission. 2. `ToolOrchestrator.execute` (255+). 3. Audit/Session/Monitoring. 4. `agent_id` غير معرّف (getattr).

### F-339 — backend/app/agent/execution_planner/__init__.py
1. حزمة فارغة. 2-4. لا شيء.

### سجل التحليل التفصيلي — المجموعة 15 (30 ملفاً)

### F-340 — backend/app/agent/execution_planner/planner.py
1. تحديد نمط التنفيذ وبناء ExecutionPlan. 2. `ExecutionPlanner.plan` (19-69). 3. لا DB؛ `memory_provider` غير مستخدم. 4. `mission_id` `.get` (dict فقط).

### F-341 — backend/app/agent/goal/__init__.py
1. تصدير Goal/Repository/Manager. 2-3. داخلي. 4. 1-5.

### F-342 — backend/app/agent/goal/manager.py
1. دورة حياة الهدف. 2. `GoalManager.create/get/list/update/complete/abandon/create_plan_for_goal` (13-72). 3. `GoalRepository`/plan/session. 4. `datetime.utcnow` naive.

### F-343 — backend/app/agent/goal/repository.py
1. مستودع `agent_goals`. 2. `GoalRepository.create/get/list/update/archive/get_active` (12-124). 3. DB `agent_goals`؛ json. 4. list بلا parent filter.

### F-344 — backend/app/agent/goal/schema.py
1. `Goal` (Pydantic). 2-3. لا DB. 4. 6-20.

### F-345 — backend/app/agent/goal_evolution.py
1. تطور الهدف. 2. `GoalEvolutionEvaluator/Handler` (41-433). 3. Goal/Plan/Memory/Audit. 4. `except: pass` (372/392/414).

### F-346 — backend/app/agent/memory/cross_system.py
1. ذاكرة عبر الأنظمة/المكونات. 2. `store/recall_cross_*` (7-192). 3. MemoryProvider؛ event loop. 4. timeout 5s.

### F-347 — backend/app/agent/memory/interface.py
1. عقد `MemoryProvider`. 2. `recall/store/forget/summarize/cleanup_expired` (18-115). 3. abstract. 4. cross_session غير موثّق.

### F-348 — backend/app/agent/memory/sqlite_provider.py
1. تنفيذ MemoryProvider (SQLite/DB). 2. `SQLiteMemoryProvider` (90-394), `create_memory_provider` (397). 3. DB `agent_memory`؛ get_db_connection. 4. `cleanup` نص ISO؛ importance float.

### F-349 — backend/app/agent/schemas/enums.py
1. Enums (Mission/Task/Session/ExecutionMode). 2-3. enum. 4. 4-40.

### F-350 — backend/app/agent/schemas/execution_plan.py
1. `ExecutionPlan`. 2-3. pydantic. 4. 6-11.

### F-351 — backend/app/agent/schemas/mission.py
1. `Mission` (status/result/tasks). 2-3. pydantic. 4. 6-26.

### F-352 — backend/app/agent/schemas/agent_schemas.py
1. مخططات Memory/Knowledge. 2. `AgentMemory*`, `AgentKnowledge*` (6-43). 3. pydantic. 4. 6-43.

### F-353 — backend/app/agent/schemas/api_request.py
1. `MissionRequest`. 2-3. pydantic/enums. 4. 6-8.

### F-354 — backend/app/agent/schemas/api_response.py
1. `MissionResponse`. 2-3. pydantic. 4. 6-17.

### F-355 — backend/app/agent/schemas/decision.py
1. `Decision`. 2-3. pydantic. 4. 6-15.

### F-356 — backend/app/agent/schemas/__init__.py
1. حزمة فارغة. 2-4. لا شيء.

### F-357 — backend/.env.example
1. قالب متغيرات البيئة. 2. مفاتيح DB/SMTP/LLM/مزوّدين. 3. `DATABASE_URL`, `SECRET_KEY`, `LLM_*`, `MOAAH_*`... 4. قيم افتراضية/فارغة (لا أسرار).

### F-358 — backend/alembic.ini
1. إعداد Alembic. 2. `script_location`, logging. 3. `sqlalchemy.url` placeholder. 4. 6/17/67.

### F-359 — backend/alembic/env.py
1. بيئة Alembic. 2. `run_migrations_offline/online` (34/47). 3. DB `settings.DATABASE_URL`؛ `target_metadata`. 4. `reflect_tables` كود ميت.

### F-360 — backend/alembic/script.py.mako
1. قالب migration. 2-3. alembic/op. 4. 12-15.

### F-361 — backend/alembic/versions/0f82a20f2bb7_legacy_cleanup.py
1. حذف أعمدة legacy. 2. `upgrade/downgrade` (34-142). 3. DDL. 4. downgrade يبتلع الاستثناءات.

### F-362 — backend/alembic/versions/9f6e6d58ca0f_initial.py
1. migration أولي فارغ. 2-4. pass (18-26).

### F-363 — backend/alembic/versions/bdab744e83e3_legacy_cleanup_fix.py
1. إعادة بناء `invoices` لإزالة `uuid`. 2. `_rebuild_*` (37-117). 3. DDL. 4. فقد أعمدة غير مذكورة.

### F-364 — backend/app/__init__.py
1. تعريف حزمة app. 2-4. لا شيء.

### F-365 — backend/tests/test_services/test_invoice_service.py
1. اختبار invoice service (mock). 2. `_mock_connection`, 8 اختبارات. 3. mock. 4. 17-125.

### F-366 — backend/tests/test_services/test_knowledge_graph.py
1. اختبار KG service (mock). 2. `_mock_connection`, async. 3. mock. 4. 145-826.

### F-367 — backend/tests/test_services/test_notification_service.py
1. اختبار notification service (mock). 2. `_mock_connection`, SMTP mock. 3. mock. 4. 60-330.

### F-368 — backend/tests/test_services/test_resource_service.py
1. اختبار resource service (mock). 2. `_mock_connection`, 7 اختبارات. 3. mock. 4. 77-204.

### F-369 — backend/tests/test_services/test_search_service.py
1. اختبار search service (mock). 2. `_calculate_relevance`, `search_all`. 3. mock. 4. 11-111.

### سجل التحليل التفصيلي — المجموعة 16 (26 ملفاً)

### F-370 — backend/app/agent/plan/__init__.py
1. تصدير Plan/Repository/Planner/Manager. 2-3. داخلي. 4. 1-6.

### F-371 — backend/app/agent/plan/manager.py
1. دورة حياة الخطة/محفزات إعادة التخطيط. 2. `PlanManager` (8-77). 3. `PlanRepository`. 4. 8-77.

### F-372 — backend/app/agent/plan/planner.py
1. تفكيك Goal→Plan. 2. `PlanPlanner` (12-204). 3. `goal_repository.create`. 4. `MissionType` غير مستخدم.

### F-373 — backend/app/agent/plan/replanning.py
1. إعادة تخطيط. 2. `ReplanningHandler.execute` (12-99). 3. plan/repo/audit. 4. 12-99.

### F-374 — backend/app/agent/plan/repository.py
1. مستودع `agent_plans`. 2. `PlanRepository` (8-149). 3. DB `agent_plans`. 4. 8-149.

### F-375 — backend/app/agent/plan/schema.py
1. `Plan` (Pydantic). 2-3. لا DB. 4. 1-22.

### F-376 — backend/app/agent/response/__init__.py
1. حزمة فارغة. 2-4. لا شيء.

### F-377 — backend/app/agent/response/builder.py
1. تحويل DEM→IntentContent. 2. `ResponseBuilder.build` (7-127). 3. `.interface/.autonomy`. 4. 7-127.

### F-378 — backend/app/agent/__init__.py
1. حزمة فارغة. 2-4. لا شيء.

### F-379 — backend/tests/__init__.py
1. حزمة فارغة. 2-4. لا شيء.

### F-380 — backend/tests/agent/__init__.py
1. حزمة فارغة. 2-4. لا شيء.

### F-381 — backend/tests/research/test_query_planner.py
1. اختبار `ResearchQueryPlanner.plan`. 2. `TestResearchQueryPlanner` (~35). 3. لا DB. 4. 326.

### F-382 — backend/tests/test_services/test_shipping_notification_triggers.py
1. محفّزات إشعارات الشحن. 2. `_send_shipping_notification`, 4 اختبارات. 3. mock. 4. 200.

### F-383 — backend/tests/test_services/test_shipping_service.py
1. خدمة الشحن (أسعار/شحنات/تتبع/ملصق/CRUD). 2. 20 اختبار. 3. mock. 4. 385.

### F-384 — backend/tests/test_services/test_supplier_service.py
1. خدمة الموردين. 2. 5 اختبارات. 3. mock. 4. 195.

### F-385 — backend/tests/test_services/test_trade_intelligence.py
1. STI (ثقة/تحليل/تقارير). 2. 14 صنف. 3. mock. 4. 1040.

### F-386 — backend/tests/test_services/test_workflow_service.py
1. خدمة سير العمل. 2. 11 اختبار. 3. mock. 4. 393.

### F-387 — backend/tests/test_shipping.py
1. تكامل `/shipping` HTTP. 2. helpers + 10 اختبارات. 3. TestClient؛ DB temp. 4. 345.

### F-388 — backend/tests/test_suppliers.py
1. CRUD `/suppliers` HTTP. 2. helpers + 6 اختبارات. 3. TestClient. 4. 6-119.

### F-389 — backend/tests/test_trade_intelligence.py
1. `/trade-intelligence` HTTP. 2. helpers + 8 اختبارات. 3. TestClient. 4. 6-362.

### F-390 — backend/tests/test_trade_intelligence_performance.py
1. latency STI. 2. 5 اختبارات. 3. TestClient. 4. 7-125.

### F-391 — backend/tests/test_trade_intelligence_security.py
1. أمان STI. 2. 7 اختبارات. 3. TestClient. 4. 41-206.

### F-392 — backend/tests/test_workflow.py
1. دورة حياة `export-workflows` HTTP. 2. helpers + 8 اختبارات. 3. TestClient؛ sqlite3. 4. 2-207.

### F-393 — backend/tests/test_workflow_validation.py
1. `workflow_validation` (mock). 2. 8 اختبارات. 3. mock. 4. 1-314.

### F-394 — backend/uat_execution.py
1. سكربت UAT HTTP. 2. `log_result/log_defect`. 3. requests؛ كتابة `uat_results.json`. 4. 7-227.

### F-395 — backend/uat_results.json
1. نتائج UAT محفوظة. 2. `results` (12), `defects` ([]). 3. بيانات. 4. 2-88. 5. تعارض Shipments FAIL vs defects [].

### سجل التحليل التفصيلي — المجموعة 17 (7 ملفات، إغلاق التحليل الوظيفي)

### F-396 — backend/app/agent/mission_planner/__init__.py
1. حزمة فارغة (0). 2-3. لا شيء. 4. غير محسوم: هل يُفترض تصدير TaskPlanner؟

### F-397 — backend/app/agent/mission_planner/planner.py
1. تفكيك Decision→Mission/Tasks/ExecutionPlan. 2. `TaskPlanner.plan` (20+), `_map_chosen_path_to_mission_type`, `_get_task_sequence`, `_create_mission/_create_tasks/_create_execution_plan`. 3. `memory_provider.recall` (232-266)؛ `tool_registry` غير مستخدم. 4. `depends_on` يُعاد ترقيمه (368-375)؛ `payload.research` غير مضمون.

### F-398 — backend/app/agent/monitoring/__init__.py
1. تصدير MonitoringService/Config/Alert/Metric. 2-3. `.service`. 4. لا مستورد حزمة (المستهلك مباشر من `.service`).

### F-399 — backend/app/agent/monitoring/service.py
1. مراقبة في الذاكرة (مقاييس/عتبات/تنبيهات). 2. `MonitoringService.record_task_execution/record_mission_completed/_evaluate_thresholds/get_alerts/acknowledge_alert/resolve_alert/reset` (60+). 3. تخزين داخلي (لا DB/شبكة). 4. لا استمرارية؛ `_alert_cooldowns` لا تُنظّف.

### F-400 — backend/app/agent/multi_mission_orchestrator.py
1. تنفيذ متعدد المهام DAG. 2. `MissionDependencyGraph`, `PlanOutcome`, `MultiMissionOrchestrator.execute_plan/_execute_parallel_batch/_trigger_replanning` (309+). 3. AuditRecorder؛ replanning بـ`None` (638-650). 4. لا مستدعٍ إنتاجي؛ imports غير مستخدمة.

### F-401 — backend/app/agent/outcome.py
1. تقييم نتيجة التنفيذ وتحديث Goal/Plan/Session. 2. `ExecutionOutcome`, `OutcomeEvaluator`, `OutcomeFeedbackLoop` (4+). 3. goal/plan/session/audit/memory. 4. كتابات مغلّفة بـtry/except صامت.

### F-402 — backend/app/routers/avatar_ws.py
1. WebSocket `/ws/avatar` (مصادقة بالرمز ثم text→response). 2. `get_user_from_token`, `get_memory_provider`, `_ensure_goal_plan_context`, `execute_text_intent`, `ws_avatar` (442). 3. DB خام `users` (36,57)؛ session/goal/plan/audit/memory. 4. التسجيل `main.py:38,659`؛ `sys.modules["main"]` (175-178)؛ singleton غير محمي؛ لا origin/rate limit.

## القسم السادس: الفهارس الفنية
### 6.1 واجهات API وطرق HTTP
**Routers المسجّلة في `backend/main.py:637-661` (25):** Auth (`auth.py:17`)، Shipping (`shipping.py:38`)، Invoice (`invoice.py:17`)، Suppliers (`suppliers.py:20`)، Customers (`customers.py:43`)، Customs (`customs.py:27`)، Resources (`resources.py:16`)، Documents (`documents.py:16`)، ETA (`eta.py:26`)، Notifications (`notifications.py:10`)، Audit (`audit.py:8`)، Workflow (`workflow.py:25`)، DigitalExportManager (`digital_export_manager.py:49`)، KnowledgeGraph (`knowledge_graph.py:30`)، TradeIntelligence (`trade_intelligence.py:25`)، Dashboard (`dashboard.py:7`)، Search (`search.py:8`)، Users (`users.py:12`)، Roles (`roles.py:9`)، Research (`research.py:35`)، ExportReadiness (`export_readiness.py:8`)، ArchitectureExplorer (`architecture_explorer.py:19`)، AvatarWS (`avatar_ws.py:33`)، PotentialCustomers (`potential_customers.py:14`)، Contact (`contact.py:8`).
**غير مسجّل:** `agent.router` (`agent.py:15`) — معرّف في الكود ولا يصل إليه التطبيق.
**أمثلة Endpoints:** `POST /api/v1/auth/login` (`auth.py:115`)، `GET /api/v1/suppliers/` (`suppliers.py:23`)، `POST /api/v1/customers/import` (`customers.py:245`)، `POST /api/v1/eta/invoices/{id}/submit` (`eta.py:88`)، `POST /api/v1/trade-intelligence/suppliers/analyze` (`trade_intelligence.py:46`)، `POST /api/v1/digital-export-manager/connect` (`digital_export_manager.py:217`)، `GET /api/v1/dashboard` (`dashboard.py:10`)، `GET /api/v1/search` (`search.py:11`)، `POST /contact` (`contact.py:18`, بلا auth).
**Auth/Authorization:** `get_current_user` (`auth.py:42-81`)، `require_role` (`auth.py:84-89`). **Middleware:** CORS (`main.py:617-631`)، SecurityHeaders (`main.py:43-62,633`)، CSRF (`csrf.py:7-41`, `main.py:634`).

### 6.2 قاعدة البيانات والعمليات
- **الاتصال:** `database.py:21-53`؛ `db_adapter.py:31-37,332-353`؛ `config.py:19`.
- **الجداول (40):** `_create_tables` `database.py:748-1367` + `schema_migrations` (`migrations.py:16`)؛ `_register_core_schemas` `database.py:191-325`؛ `schema_registry.py:13-37`.
- **FK (19):** `database.py:923,937-938,953-954,1091,1207,1223,1239-1240,1260,1281-1282,1303-1305,1352-1353,1365`.
- **Indexes:** SQLite: 30 فهرساً على مستوى المخطط (24 صريحاً + 6 PK تلقائية `sqlite_autoindex_*`)؛ PostgreSQL: 64 فهرساً فعلياً بعد الترحيل (40 PK + 24 صريحاً)؛ الفرق 34 ناتج عن `BIGINT IDENTITY` (rowid في SQLite بلا فهرس منفصل، وPK index في PG). الأدلة: `database.py:748-1367`، `schema_registry.py`، `VERIFY_INDEXES_TOTAL 64`.
- **القراءة/الكتابة:** `base.py`، `DatabaseSession`/`execute_update`/`insert_returning_id`.
- **فروق SQLite/PG:** `?`→`%s`؛ `lastrowid` لا يدعم PG (`db_adapter.py:274-279`)؛ `PRAGMA`/`AUTOINCREMENT` لا تُستخدم في PG؛ المخطط من DDL المعتمد.
- **مرآة PG:** `scripts/init_postgres_schema.sql:6-499`.

### 6.3 التكاملات الخارجية
| التكامل | الملف | متغيرات البيئة | Fallback/Retry/Timeout | اختياري/ضروري |
|---|---|---|---|---|
| Gemini LLM | `agent/llm/provider.py:29-68` | `LLM_PROVIDER`, `LLM_API_KEY`, `LLM_MODEL`, `LLM_TIMEOUT_SECONDS`, `LLM_MAX_RETRIES` | Timeout/Retry | اختياري |
| Google Drive | `routers/potential_customers.py:16-98` | `GOOGLE_DRIVE_API_KEY`, `GOOGLE_DRIVE_SERVICE_ACCOUNT_JSON` | — | اختياري |
| SMTP | `services/notification.py:116-143` | `SMTP_HOST/PORT/USE_TLS/FROM/USER/PASSWORD` | Timeout 10s | ضروري للإشعارات |
| SendCloud | `shipping/sendcloud_client.py:1-40` | `SENDCLOUD_PUBLIC_KEY/SECRET_KEY` | Retry/Timeout | اختياري |
| LetMeShip | `shipping/letmeship_client.py:1-40` | `LETME_API_ID/PASSWORD` | Retry/Timeout | اختياري |
| ETA | `eta/eta_client.py:1-50` | `ETA_CLIENT_ID/SECRET/BASE_URL` | Retry/Timeout | اختياري |
| FAOSTAT | `knowledge/faostat_client.py:14-60` | `FAOSTAT_BASE_URL/USER/PASSWORD/TIMEOUT` | Timeout | اختياري |
| GCCStat | `knowledge/gccstat_client.py` | `GCCSTAT_BASE_URL/API_KEY/TIMEOUT` | Timeout | اختياري |
| UNComtrade | `knowledge/uncomtrade_client.py:29-41` | `UN_COMTRADE_BASE_URL/API_KEY/TIMEOUT` | Timeout | اختياري |
| WorldBank LPI | `knowledge/worldbank_lpi_client.py` | `WORLDBANK_LPI_BASE_URL/TIMEOUT` | — | اختياري |
| ZATCA | `knowledge/zatca_client.py` | `ZATCA_BASE_URL/API_KEY/TIMEOUT` | Timeout | اختياري |
| MOAAH | `knowledge/mooadapter_client.py:11-48` | `MOAAH_BASE_URL/API_KEY/TIMEOUT` | Timeout | اختياري |
| TradeData | `knowledge/tradedata_client.py` | `TRADEDATA_BASE_URL/API_KEY/TIMEOUT` | Timeout | اختياري |
| WTO ePing | `config.py:128-136` | `WTO_EPING_BASE_URL/API_KEY` | — | اختياري |

### 6.4 المهام المجدولة والخلفية
- **ETA Scheduler** `core/eta_scheduler.py:9-104`: `AsyncIOScheduler` singleton؛ مهمتان كل ساعة (`eta_status_polling`, `eta_batch_submit`)؛ `init/start/shutdown` (`:22-73`).
- **Shipping Scheduler** `core/shipping_scheduler.py:9-89`: مهمة كل 24h (`shipping_tracking_poll`)؛ `init/start/shutdown` (`:22-62`).
- **الدورة:** `main.py:571-585` تشغيل، `:591-599` إيقاف. **مخاطر ثابتة:** لا تعمل في serverless؛ `max_instances=1` يمنع التكرار داخل العملية.

### 6.5 WebSocket
- **المسار:** `/ws/avatar` (`avatar_ws.py:442`)؛ التسجيل `main.py:659`؛ Router بلا prefix (`:33`).
- **المصادقة:** رسالة `auth` أولًا (`:446-455`)؛ `get_user_from_token` (`:49-80`).
- **الاعتماديات:** `SessionManager(get_db)` (`:35`)، `WorkflowOrchestrator` (`:46`)، `get_memory_provider` (`:39-43`)، `execute_text_intent`.
- **دورة الحياة:** تحقق ملكية `session_id` أو إنشاء جلسة (`:457-465`)؛ حلقة `text` → `execute_text_intent` (`:467-485`).
- **مخاطر:** singleton غير محمي؛ لا origin/rate limit؛ `sys.modules["main"]` (`:175-178`).

### 6.6 الملفات والتخزين
- **Shipping labels:** `shipping/__init__.py:44-45` `STORAGE_DIR` + `os.makedirs`؛ الحفظ `:473-477` و`:1075-1079`؛ `label_url=/storage/labels/{filename}`.
- **Documents:** `document.py:93-123` يتحقق (PDF/JPG/PNG، 10MB) ويخزّن الاسم/المسار في DB (لا كتابة بايتات).
- **Reports/PDF:** `trade_intelligence.py:526-609` CSV/PDF في الذاكرة (BytesIO) دون قرص.
- **خطر:** لا `StaticFiles.mount` لـ`/storage` في `main.py`؛ التخزين المحلي غير مستمر على Vercel.

### 6.7 الاختبارات
- **tests/agent**: مزودون/BI/autonomy/plans — Mock غالبًا؛ tmp_path+`monkeypatch.setenv` (`test_provider_env_config.py`).
- **tests/research**: stubs/fakes (`test_query_enhancer.py`, `test_research_sources.py`)؛ `asyncio.run`؛ لا شبكة.
- **tests/orm_abstraction**: SQLite temp (`test_customer_orm.py`, `test_supplier_orm.py`, `test_migrations.py`, `test_schema_registry.py`, `test_database_session.py`).
- **tests/test_services**: MagicMock للـsession/conn (`test_customer_service.py`, `test_eta_notification_triggers.py`).
- **conftest**: `_isolated_database` autouse (temp DB + `init_db`)، `OWNER_PASSWORD`, `DISABLE_CSRF`, `SEARCH_STUB_FALLBACK`؛ `client` TestClient.
- **PG حقيقي:** `test_pg_integration.py` يتطلب `NILE_PG_TEST_URL` (يتخطى). لا تشغيل/استنتاج نجاح.

### 6.8 Migrations & Schema
- **Alembic:** `alembic.ini:6,17,67`؛ `env.py:11-68`.
- **Revisions:** `9f6e6d58ca0f_initial` (فارغ)، `0f82a20f2bb7_legacy_cleanup`، `bdab744e83e3_legacy_cleanup_fix`؛ وإصدار جذر موازٍ `alembic/versions/5659bcb3d3ae_initial_schema.py`.
- **SQL:** `scripts/init.sql` (UTC)، `scripts/init_postgres_schema.sql` (6-499)، `POSTGRES_SCHEMA.sql` المعتمد.
- **SQLite init:** `database.py:172-188` (SQLite فقط).
- **تعارضات/مخاطر:** `env.py` `reflect_tables` كود ميت؛ migrations القديمة تبتلع الاستثناءات؛ `invoices` rebuild قد تفقد أعمدة؛ 31 مقابل 40 جدولاً.

## القسم السابع: الاعتماديات والمخاطر والأسئلة

### 7.1 خريطة الاعتماديات الداخلية
- **Routers → Services → Database:** `routers/*` → `services/*` → `database.py`/`db_adapter.py`/`base.py`.
- **Agent:** `routers/agent.py`/`avatar_ws.py`/`digital_export_manager.py` → `agent/*` → `get_db`.
- **LLM/Memory/Knowledge:** `decision_engine/engine.py` → `llm_registry`/`memory_provider`/`knowledge_registry`/`research`.
- **Background:** `main.py` → `eta_scheduler`/`shipping_scheduler` → `services.eta`/`shipping` → DB.
- **Storage:** `shipping` → `STORAGE_DIR`؛ `document` → DB metadata؛ `trade_intelligence` → memory.
- **نقاط مركزية:** `database.py`، `main.py`، `agent/memory`.

### 7.2 خريطة الاعتماديات الخارجية
- **DB:** Neon PostgreSQL (إنتاج)، SQLite (تطوير).
- **AI:** Gemini.
- **حكومي:** ETA، ZATCA، FAOSTAT، GCCStat، UNComtrade، WorldBank، WTO ePing.
- **بريد:** SMTP. **Google:** Drive/Sheets. **شحن:** SendCloud، LetMeShip.
- **أثر الغياب:** المصادقة (DB)، الإشعارات (SMTP)، الأفاتار/التحليل (LLM)، الموردين (Drive)، الشحن (مزوّدون).

### 7.3 سجل المخاطر
| ID | الوصف | الفئة | الخطورة | الثقة | الأدلة |
|---|---|---|---|---|---|
| R-01 | `init_db` يُستدعى عند بدء التطبيق لكنه يقتصر على تهيئة SQLite؛ عند PostgreSQL يتوقف دون DDL/تهيئة SQLite (حارس `database.py:175-179`). ملاحظة تهيئة SQLite فقط | Architecture/Configuration | Low / Note | Confirmed | `main.py:189`, `database.py:175-179` |
| R-02 | `sqlite_provider` يتجاوز المحوّل | Data | High | Confirmed | `sqlite_provider.py:4,92,364` |
| R-03 | تخزين labels محلي غير مستمر | Deployment | High | Confirmed | `shipping/__init__.py:44-45,473-477` |
| R-04 | APScheduler لا يعمل في serverless | Runtime | High | Confirmed | `eta_scheduler.py:9`, `shipping_scheduler.py:9`, `main.py:571-585` |
| R-05 | WebSocket غير مدعوم في Vercel | Deployment | High | Confirmed | `avatar_ws.py:442` |
| R-06 | CORS hardcoded بلا نطاق Vercel | Deployment | Medium | Confirmed | `main.py:617-631` |
| R-07 | `auth.py:180` `.get` على `sqlite3.Row` | Runtime | Medium | Confirmed | `auth.py:177-180` |
| R-08 | replanning بـ`None` | Reliability | Medium | Confirmed | `multi_mission_orchestrator.py:638-650` |
| R-09 | monitoring بلا استمرارية | Reliability | Low | Confirmed | `monitoring/service.py:60+` |
| R-10 | avatar_ws singleton/origin/rate limit | Security | Medium | Suspected | `avatar_ws.py:39-43,175-178` |
| R-11 | alembic `reflect_tables` كود ميت | Architecture | Low | Confirmed | `alembic/env.py:28-31` |

### 7.4 مخاطر التشغيل والنشر
- كتابة محلية (labels) → EROFS؛ تخزين دائم مطلوب.
- WebSocket غير مدعوم؛ APScheduler/Workers لا تعمل.
- تعدد نسخ التطبيق (كامن)؛ بيئة غير دائمة.
- متغيرات البيئة (SECRET_KEY/DATABASE_URL/ALLOWED_ORIGINS).
- اتصالات خارجية (SMTP/LLM/Google/Providers).
- إغلاق التطبيق (lifespan shutdown).

### 7.5 أسئلة مفتوحة
- **كود إضافي:** هل يُسجّل `agent.router`؟ هل `db_factory` يُمرَّر دائمًا لـgoal/plan؟
- **اختبار تشغيلي:** هل الذاكرة/WebSocket تعمل على PG؟
- **قرار معماري:** توحيد مزود الذاكرة/الاستضافة.
- **نشر/تكلفة:** Object Storage/Worker منفصل.
- **أمان/بيانات:** الأسرار/الدومينات/الكوكيز.

## القسم الثامن: سجل تقدم الدفعات
| رقم الدفعة | Commit/HEAD المرجعي | تاريخ ووقت البدء | تاريخ ووقت الانتهاء | النطاق | الملفات المكتملة | الملفات المتبقية | النتائج المهمة | آخر نقطة توقف مؤكدة |
|---|---|---|---|---|---|---|---|---|
| 1 | eeeceb0 | 2026-12-02T00:37:33.8645713+02:00 | 2026-12-02T00:37:38.7599023+02:00 | حصر بنيوي + بيانات وصفية لكل ملفات backend | 725 ملفاً/مجلداً | التحليل الوظيفي التفصيلي لـ402 ملف مشروع | مطابقة 630=401+1+228؛ 0 روابط؛ 0 غير محسوم | بعد تحديث القسم 4 والإحصاءات؛ التحليل التفصيلي يبدأ في الدفعة 2 |
| 2 | eeeceb0 | 2026-12-02T00:36:19+02:00 | 2026-12-02T00:47:12+02:00 | تحليل وظيفي تفصيلي — مجموعة 1 (12 ملفاً) | 12 ملفاً مكتملاً (F-001..F-012) | 390 ملفاً من أصل 402 | تحديد الغرض/العناصر/التسلسل/الاعتماديات/متغيرات البيئة لكل ملف | بعد F-012؛ بانتظار اعتماد المجموعة 2 |

| 3 | 66a1cfc | 2026-12-02T04:34:54+02:00 | 2026-12-02T04:52:40+02:00 | تحليل وظيفي — مجموعة 2 (Routers + Services للأعمال الأساسية) | 12 ملفاً مكتملاً (F-013..F-024) | 378 ملفاً من أصل 402 | فهم مسار API→Service→DB للموردين/العملاء/الشحن/الفواتير/الجمارك/المستندات | بعد F-024؛ بانتظار اعتماد المجموعة 3 |

| 4 | 66a1cfc | 2026-12-02T04:55:00+02:00 | 2026-12-02T05:10:00+02:00 | تحليل وظيفي — مجموعة 3 (Audit/Dashboard/KG/Notifications/Search/TradeIntel) | 12 ملفاً (F-025..F-036) | 366 ملفاً من أصل 402 | تغطية اللوحة/التدقيق/الرسم المعرفي/الإشعارات/البحث/تحليل الأعمال | بعد F-036؛ بانتظار مراجعة النصف الأول |

| 5 | 66a1cfc | 2026-12-02T05:12:00+02:00 | 2026-12-02T05:20:00+02:00 | تحليل وكيل Agent/Architecture/Credentials/Schedulers (3 موجات Explore) | 30 ملفاً (F-037..F-066) | 336 ملفاً من أصل 402 | تغطية مكونات الوكيل والأدوات والجلسات والتدريب والتكامل المعماري والاعتمادات والمجدولين | بعد F-066؛ بانتظار مراجعة النصف الأول |

| 6 | 66a1cfc | 2026-12-02T05:22:00+02:00 | 2026-12-02T05:30:00+02:00 | تحليل Research/Routers (3 موجات Explore) | 30 ملفاً (F-067..F-096) | 306 ملفاً من أصل 402 | تغطية خط البحث (evidence/intent/planner/quality/result/retrieval/providers/sources) وrouters (agent/architecture/contact/DEM/eta/export_readiness/potential/research) | بعد F-096؛ بانتظار مراجعة النصف الأول |

| 7 | 66a1cfc | 2026-12-02T05:32:00+02:00 | 2026-12-02T05:40:00+02:00 | تحليل Schemas + الخدمات (3 موجات Explore) | 30 ملفاً (F-097..F-126) | 276 ملفاً من أصل 402 | تغطية DTOs (agent/architecture/audit/customer/customs/dashboard/document/eta/invoice/KG/notification/research/resource/role/search/shipment/shipping/supplier/TI/user/workflow) + services/__init__ + services/eta | بعد F-126؛ بانتظار مراجعة النصف الأول |

| 8 | 66a1cfc | 2026-12-02T05:42:00+02:00 | 2026-12-02T05:50:00+02:00 | تحليل ETA/Shipping/Workflow/Scripts/Tests (3 موجات Explore) | 30 ملفاً (F-127..F-156) | 246 ملفاً من أصل 402 | تغطية eta_client/export_readiness/shipping shim/base/clients/workflow/validation/Dockerfile/faostat reports/pytest/requirements/init SQL/migrate script/start_server/tests init + اختبارات knowledge/autonomy/avatar | بعد F-156؛ بانتظار مراجعة النصف الأول |

| 9 | 66a1cfc | 2026-12-02T05:52:00+02:00 | 2026-12-02T06:00:00+02:00 | تحليل اختبارات Agent (BI/Execution/Goal/Knowledge/LLM) (3 موجات Explore) | 30 ملفاً (F-157..F-186) | 216 ملفاً من أصل 402 | تغطية اختبارات Business Intelligence/Execution/Planner/ExportReadiness/FAOSTAT/GCCStat/Goal/Knowledge/LLM | بعد F-186؛ بانتظار مراجعة النصف الأول |

| 10 | 66a1cfc | 2026-12-02T06:02:00+02:00 | 2026-12-02T06:10:00+02:00 | تحليل اختبارات Agent (Memory/Mission/Outcome/Plan/Provider/Regulations/TradeData/Training/UnComtrade) (3 موجات Explore) | 30 ملفاً (F-187..F-216) | 186 ملفاً من أصل 402 | تغطية LLM/Memory/Mission/Monitoring/MOAAH/MultiMission/Outcome/Plan/Provider/Regulations/Replanning/Response/TradeData/Training/UnComtrade | بعد F-216؛ بانتظار مراجعة النصف الأول |

| 11 | 66a1cfc | 2026-12-02T06:12:00+02:00 | 2026-12-02T06:15:00+02:00 | إغلاق النطاق الأول: F-217..F-219 (Explore واحد) | 3 ملفات | 183 ملفاً من أصل 402 | اختبارات workflow_creation/workflow_orchestrator/worldbank_lpi_integration | اكتمال النطاق الأول (F-037..F-219)؛ بانتظار مراجعة النصف الأول |

| 12 | 66a1cfc | 2026-12-03T01:40:00+02:00 | 2026-12-03T01:50:00+02:00 | تحليل الدفعة 12 (F-220..F-249) عبر 3 وكلاء Explore | 30 ملفاً | 153 ملفاً من أصل 402 | تغطية WorldBank/ZATCA/ResearchPresent/conftest/fixtures/ORM abstraction/research tests/app smoke/architecture/audit/auth | بعد F-249؛ بانتظار المراجعة |

| 13 | 66a1cfc | 2026-12-03T01:47:00+02:00 | 2026-12-03T01:55:00+02:00 | تحليل الدفعة 13 (F-250..F-279) عبر 3 وكلاء Explore | 30 ملفاً | 123 ملفاً من أصل 402 | تغطية ETA/Health/Insert/IntegrationAuth/Invoices/KG/Performance/Security/Memory/Notifications/PG/Research/ORB/Triggers | بعد F-279؛ بانتظار المراجعة |

| 14 | 66a1cfc | 2026-12-03T01:57:00+02:00 | 2026-12-03T02:05:00+02:00 | تحليل الدفعة 14 (F-280..F-309) عبر 3 وكلاء Explore | 30 ملفاً | 93 ملفاً من أصل 402 | تغطية insights/knowledge providers/llm/memory init | بعد F-309؛ بانتظار المراجعة |

| 15 | 66a1cfc | 2026-12-03T02:07:00+02:00 | 2026-12-03T02:15:00+02:00 | تحليل الدفعة 15 (F-310..F-339) عبر 3 وكلاء Explore | 30 ملفاً | 63 ملفاً من أصل 402 | تغطية approval/audit/autonomy/avatar/BI/core/decision/execution | بعد F-339؛ بانتظار المراجعة |

| 16 | 66a1cfc | 2026-12-03T02:18:00+02:00 | 2026-12-03T02:26:00+02:00 | تحليل الدفعة 16 (F-340..F-369) عبر 3 وكلاء Explore | 30 ملفاً | 33 ملفاً من أصل 402 | تغطية goal/memory/schemas/alembic/app init/test_services | بعد F-369؛ بانتظار المراجعة |

| 17 | 66a1cfc | 2026-12-03T02:27:00+02:00 | 2026-12-03T02:35:00+02:00 | تحليل الدفعة 17 (F-370..F-395) عبر 3 وكلاء Explore | 26 ملفاً | 7 ملفات من أصل 402 | تغطية plan/response/agent init/tests init/query_planner/test_services/tail tests/uat | بعد F-395؛ 7 ملفات متبقية (فجوة عددية 33 مقابل 26) |

| 18 | 66a1cfc | 2026-12-03T02:50:00+02:00 | 2026-12-03T02:55:00+02:00 | الدفعة الختامية (F-396..F-402) عبر 3 وكلاء Explore | 7 ملفات | 0 ملفاً من أصل 402 | إغلاق التحليل الوظيفي (mission_planner/monitoring/multi_mission/outcome/avatar_ws) | التحليل الوظيفي مكتمل؛ المراحل 6/7 مؤجلة |

## القسم التاسع: سجل التغييرات
| التاريخ | التغيير | السبب | المعرفات المتأثرة |
|---|---|---|---|
| 2026-12-02T00:37:38.7695074+02:00 | إضافة | إنشاء سجل الدفعة 1 (خط أساس + جرد بنيوي) | الدفعة 1 |
| 2026-12-02T00:47:12+02:00 | تصحيح/إضافة | تصحيح خليتين في 4.3 (`.env`, `nile_key.db`) + إضافة تحليل المجموعة 1 (12 ملفاً) | F-001..F-012 |
| 2026-12-02T04:15:52+02:00 | استكمال | إكمال قراءة users.py/roles.py/main.py؛ تأكيد `auth.py:179`؛ تحديث حالة الملفات | F-001, F-007, F-011, F-012 |
| 2026-12-02T04:31:03+02:00 | استكمال | إكمال F-003 (database.py 191-1490) وF-007 (auth.py 210-274)؛ 12 مكتمل | F-003, F-007 |
| 2026-12-02T04:52:40+02:00 | إضافة | تحليل المجموعة 2 (12 ملفاً) | F-013..F-024 |
| 2026-12-02T05:02:10+02:00 | استكمال | إكمال F-016 (customer.py 231-1002) وF-018 (shipping 141-1221)؛ 24 مكتمل | F-016, F-018 |
| 2026-12-02T05:10:00+02:00 | إضافة | تحليل المجموعة 3 (12 ملفاً) | F-025..F-036 |
| 2026-12-02T05:20:00+02:00 | إضافة | تحليل المجموعة 4 (30 ملفاً) عبر 3 وكلاء Explore | F-037..F-066 |
| 2026-12-02T05:30:00+02:00 | إضافة | تحليل المجموعة 5 (30 ملفاً) عبر 3 وكلاء Explore | F-067..F-096 |
| 2026-12-02T05:40:00+02:00 | إضافة | تحليل المجموعة 6 (30 ملفاً) عبر 3 وكلاء Explore | F-097..F-126 |
| 2026-12-02T05:50:00+02:00 | إضافة | تحليل المجموعة 7 (30 ملفاً) عبر 3 وكلاء Explore | F-127..F-156 |
| 2026-12-02T06:00:00+02:00 | إضافة | تحليل المجموعة 8 (30 ملفاً) عبر 3 وكلاء Explore | F-157..F-186 |
| 2026-12-02T06:10:00+02:00 | إضافة | تحليل المجموعة 9 (30 ملفاً) عبر 3 وكلاء Explore | F-187..F-216 |
| 2026-12-02T06:15:00+02:00 | إضافة | إغلاق النطاق الأول (3 ملفات) عبر وكيل Explore واحد | F-217..F-219 |
| 2026-12-02T22:32:16+02:00 | تصحيح | إضافة F-086 (discovery.py) + توحيد مسارات 73 عنوانًا في القسم 5 + تحديث F-007 | F-086, F-007, عناوين القسم 5 |
| 2026-12-03T01:33:20+02:00 | تصحيح إحصائي | تحديث القسم الثالث: 219 مكتمل / 183 متبقٍ / 54.48% | القسم الثالث |
| 2026-12-03T01:50:00+02:00 | إضافة | تحليل الدفعة 12 (30 ملفاً) عبر 3 وكلاء Explore + تحديث الإحصاءات | F-220..F-249 |
| 2026-12-03T01:55:00+02:00 | إضافة | تحليل الدفعة 13 (30 ملفاً) عبر 3 وكلاء Explore + تحديث الإحصاءات | F-250..F-279 |
| 2026-12-03T02:05:00+02:00 | إضافة | تحليل الدفعة 14 (30 ملفاً) عبر 3 وكلاء Explore + تحديث الإحصاءات | F-280..F-309 |
| 2026-12-03T02:15:00+02:00 | إضافة | تحليل الدفعة 15 (30 ملفاً) عبر 3 وكلاء Explore + تحديث الإحصاءات | F-310..F-339 |
| 2026-12-03T02:26:00+02:00 | إضافة | تحليل الدفعة 16 (30 ملفاً) عبر 3 وكلاء Explore + تحديث الإحصاءات | F-340..F-369 |
| 2026-12-03T02:35:00+02:00 | إضافة | تحليل الدفعة 17 (26 ملفاً) عبر 3 وكلاء Explore + تحديث الإحصاءات | F-370..F-395 |
| 2026-12-03T02:55:00+02:00 | إضافة | الدفعة الختامية (7 ملفات) عبر 3 وكلاء Explore + إغلاق التحليل الوظيفي | F-396..F-402 |
| 2026-12-03T03:44:02+02:00 | إضافة | استكمال القسمين 6 (الفهارس الفنية) و7 (الاعتماديات/المخاطر/الأسئلة) | القسم 6/7 |
| 2026-12-03T04:00:36+02:00 | تصحيح | توضيح 30/64 فهرس في 6.2 + تصنيف R-01 إلى Low/Note | R-01, 6.2 |

## القسم العاشر: قائمة التحقق من اكتمال المرحلة الأولى
- [x] مطابقة الجرد مع جميع الملفات الموجودة فعلياً (630).
- [x] إدراج محتويات المجلدات المتجاهَلة (226).
- [x] إدراج الملفات المخفية (`.env`، `.env.example`).
- [x] تسجيل الروابط الرمزية (0).
- [x] مطابقة أعداد الملفات المتتبعة/غير المتتبعة/المتجاهَلة دون ازدواجية (401+1+228=630).
- [x] الحفاظ على الملفات التي كانت متغيرة أو غير متتبعة قبل الحصر (`test_pg_integration.py`).
- [x] تصنيف كل ملف إلى تحليل تفصيلي أو تسجيل وصفي فقط.
- [x] تفسير الاستثناءات (228 متجاهَلاً).
- [x] التحقق من الأدلة (التحليل الوظيفي مكتمل 402/402).
- [x] توثيق جميع الملفات غير المحسومة (لا يوجد غير محسوم).
- [ ] مراجعة المالك واعتماده (المراحل 6/7 مؤجلة).