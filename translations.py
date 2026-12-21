"""UI text for the mill app. Every key must exist in both "en" and "ar".
Templates use {{ t.key }}; JavaScript uses T.key (see base.html)."""

TRANSLATIONS = {
    "en": {
        "mill_name": "Al Mohandes Modern Mills", "mill_name_ar": "مطاحن المهندس الحديثة",
        "dashboard": "Dashboard", "wheat_intake": "Wheat Intake", "intake_history": "Intake History",
        "conditioning": "Conditioning", "conditioning_history": "Conditioning History", "vendors": "Vendors",
        "packing": "Packing", "stock": "Stock", "reports": "Reports", "admin": "Admin", "logout": "Logout",
        "flour_sales": "Flour Sales",
        "milling": "Milling", "enter_system": "Enter System", "login": "Login", "username": "Username",
        "password": "Password", "add": "Add", "save": "Save", "update": "Update", "delete": "Delete",
        "edit": "Edit", "cancel": "Cancel", "admin_panel": "Admin Panel", "manage_vendors": "Manage Vendors",
        "manage_stock": "Manage Stock", "stock_control": "Stock Control",
        "intake_packing_edit_note": "Intake & Packing can be edited from their respective pages",
        "truck_number": "Truck Number", "vendor": "Vendor", "vendor_name": "Vendor Name",
        "gross_weight": "Gross Weight", "tare_weight": "Tare Weight", "net_weight": "Net Weight",
        "moisture": "Moisture %", "protein": "Protein %", "impurities": "Impurities %",
        "save_intake": "Save Intake", "example_vendor_1": "Al-Nour Trading",
        "example_vendor_2": "Delta Wheat Co.", "new_vendor": "New Vendor", "edit_vendor": "Edit Vendor",
        "related_intake_optional": "Related Intake (Optional)", "not_linked": "Not Linked",
        "intake": "Intake", "initial_moisture": "Initial Moisture %", "target_moisture": "Target Moisture %",
        "added_water": "Added Water (L)", "tempering_hours": "Tempering Hours",
        "save_conditioning_log": "Save Conditioning Log", "packing_line": "Packing Line",
        "packing_lines": "Packing Lines", "product": "Product", "bag_size": "Bag Size (kg)",
        "bag_count": "Bag Count", "bag_weight": "Bag Weight", "record_packing": "Record Packing",
        "save_packing": "Save Packing", "new_packing_session": "New Packing Session",
        "flour": "Flour", "bran": "Bran", "milling_lines": "Milling Lines",
        "milling_line": "Milling Line", "wheat_used": "Wheat Used", "extraction_rate": "Extraction Rate",
        "quantity": "Quantity", "from_date": "From Date", "to_date": "To Date",
        "generate_report": "Generate Report", "date": "Date", "live_weighbridge": "Live Weighbridge",
        "current_weight": "Current Weight", "weighbridge": "Weighbridge", "daily_capacity": "Daily Capacity",
        "system_status": "System Status", "operational": "Operational", "tons_day": "Tons/Day",
        "online": "Online", "offline": "Offline", "kg": "kg", "operator": "Operator",
        "role": "Role", "created_at": "Created At",
        # Packing production translations
        "packing_production": "Packing Production", "live_packing_scale": "Live Packing Scale",
        "checking": "Checking", "total_weight": "Total Weight", "bags": "bags",
        "record_production": "Record Production", "product_type": "Product Type",
        "select_product": "Select Product", "flour_72": "Flour 72%", "flour_82": "Flour 82%",
        "semolina": "Semolina", "fine_bran": "Fine Bran", "coarse_bran": "Coarse Bran",
        "auto_captured": "Auto-captured from scale", "calculated_auto": "Calculated automatically",
        "production_line": "Production Line", "line_1": "Line 1", "line_2": "Line 2",
        "shift": "Shift", "morning": "Morning", "evening": "Evening", "night": "Night",
        "operator_name": "Operator Name", "notes": "Notes", "optional_notes": "Optional notes",
        "reset": "Reset", "save_production": "Save Production",
        # Accounting - Toll Milling
        "accounting": "Accounting", "pricing_configuration": "Pricing Configuration",
        "milling_fee": "Milling Fee", "coarse_bran_share": "Coarse Bran Revenue Share",
        "coarse_bran_price": "Coarse Bran Price", "weighbridge_fee": "Weighbridge Fee (Non-customers)",
        "save_rates": "Save Rates", "rates_saved": "Rates saved successfully!",
        "revenue_sources": "Revenue Sources", "revenue_source": "Revenue Source",
        "revenue_breakdown": "Revenue Breakdown", "expense_breakdown": "Expense Breakdown",
        "monthly_trend": "Monthly Trend", "profit_analysis": "Profit Analysis",
        "milled_today": "Milled Today", "tons": "Tons", "ton": "Ton", "weighing": "Weighing",
        "this_month": "This Month", "add_other_revenue": "Add Other Revenue",
        "revenue_description_placeholder": "e.g., Equipment rental, consultation fee",
        "milling_revenue": "Milling Fee Revenue", "bran_revenue": "Coarse Bran Revenue",
        "weighbridge_revenue": "Weighbridge Revenue", "other_revenue": "Other Revenue",
        "labor": "Labor & Salaries", "wheat_transport": "Wheat Transportation",
        "bags_expense": "Flour & Bran Bags", "electricity": "Electricity", "water": "Water",
        "maintenance": "Maintenance & Repairs", "select_category": "Select Category...",
        "confirm_delete": "Are you sure you want to delete this expense?",
        "rate": "Rate", "amount": "Amount", "percentage": "Percentage",
        "category": "Category", "description": "Description", "actions": "Actions",
        "apply": "Apply", "all": "All", "total": "Total", "add_expense": "Add Expense",
        "print": "Print", "export_excel": "Export to Excel", "profit": "Profit",
        "revenue": "Revenue", "expenses": "Expenses", "net_profit": "Net Profit",
        "total_revenue": "Total Revenue", "total_expenses": "Total Expenses",
        "filters": "Filters", "invoices": "invoices", "price": "Price",
        "customer": "Customer", "invoice_number": "Invoice Number",
        # Maintenance System
        "maintenance_system": "Maintenance", "system": "System", "maintenance_schedule": "Maintenance Schedule",
        "maintenance_history": "Maintenance History", "maintenance_logs": "Maintenance Logs",
        "maintenance_tasks": "Maintenance Tasks", "equipment": "Equipment",
        "equipment_registry": "Equipment Registry", "spare_parts": "Spare Parts",
        "spare_parts_inventory": "Spare Parts Inventory", "overdue": "Overdue",
        "due_soon": "Due Soon", "low_stock": "Low Stock", "upcoming": "Upcoming",
        "within_7_days": "Within 7 Days", "next_30_days": "Next 30 Days",
        "scheduled_maintenance": "Scheduled Maintenance", "add_schedule": "Add Schedule",
        "log": "Log", "logged_successfully": "Logged Successfully",
        "task": "Task", "task_description": "Task Description",
        "performed_by": "Performed By", "parts_used": "Parts Used",
        "parts_cost": "Parts Cost", "labor_hours": "Labor Hours",
        "labor_cost": "Labor Cost", "downtime": "Downtime",
        "minutes": "Minutes", "next_due": "Next Due",
        "duration": "Duration", "complete": "Complete",
        "log_type": "Log Type", "preventive": "Preventive",
        "breakdown": "Breakdown", "inspection": "Inspection",
        "calibration": "Calibration", "records": "Records",
        "total_cost": "Total Cost", "total_downtime": "Total Downtime",
        "equipment_type": "Equipment Type", "motor": "Motor", "conveyor": "Conveyor",
        "critical": "Critical", "high": "High", "medium": "Medium", "low": "Low",
        "code": "Code", "type": "Type", "location": "Location",
        "view_details": "View Details", "part_code": "Part Code",
        "part_name": "Part Name", "min_stock": "Min Stock", "unit_cost": "Unit Cost",
        "supplier": "Supplier", "add_equipment": "Add Equipment",
        "add_part": "Add Part", "adjust_stock": "Adjust Stock",
        "ok": "OK", "summary": "Summary", "select": "Select",
        "days": "Days",
        # Stock Management
        "total_flour": "Total Flour",
        "total_bran": "Total Bran", "total_bags": "Total Bags",
        "items": "Items", "products_stock": "Products Stock",
        "stock_movements": "Stock Movements", "low_stock_alerts": "Low Stock Alerts",
        "current_stock": "Current Stock", "recent_movements": "Recent Movements", "movement_type": "Movement Type",
        "stock_in": "Stock In", "stock_out": "Stock Out",
        "adjustment": "Adjustment", "balance": "Balance",
        "items_running_low": "Items Running Low", "minimum_level": "Minimum Level",
        "deficit": "Deficit", "restock": "Restock",
        "all_stock_good": "All stock levels are good!",
        "stock_adjusted_successfully": "Stock adjusted successfully",
        "minimum": "Minimum", "movement": "Movement",
        "after": "After", "before": "Before",
        # Packing BX-3
        "reset_session": "Reset Session",
        "bags_today": "Bags Today", "last_bag": "Last Bag",
        "recent_bags": "Recent Bags", "no_bags_yet": "No bags completed yet",
        "underweight": "Underweight", "overweight": "Overweight",
        "confirm_record_production": "Save this production batch to database?",
        "production_recorded": "Production Recorded",
        "confirm_reset_session": "Reset bag counter for new session?",
        "session_reset": "Session Reset Successfully"
    },
    "ar": {
        "mill_name": "Al Mohandes Modern Mills", "mill_name_ar": "مطاحن المهندس الحديثة",
        "dashboard": "لوحة التحكم", "wheat_intake": "استلام القمح", "intake_history": "سجل الاستلام",
        "conditioning": "الترطيب", "conditioning_history": "سجل الترطيب", "vendors": "العملاء",
        "packing": "التعبئة", "stock": "المخزون", "reports": "التقارير", "admin": "الإدارة",
        "flour_sales": "مبيعات الدقيق",
        "logout": "تسجيل الخروج", "milling": "الطحن", "enter_system": "دخول النظام",
        "login": "تسجيل الدخول", "username": "اسم المستخدم", "password": "كلمة المرور",
        "add": "إضافة", "save": "حفظ", "update": "تحديث", "delete": "حذف", "edit": "تعديل",
        "cancel": "إلغاء", "admin_panel": "لوحة الإدارة", "manage_vendors": "إدارة العملاء",
        "manage_stock": "إدارة المخزون", "stock_control": "التحكم في المخزون",
        "intake_packing_edit_note": "يمكن تعديل الاستلام والتعبئة من صفحاتها الخاصة",
        "truck_number": "رقم الشاحنة", "vendor": "العميل", "vendor_name": "اسم العميل",
        "gross_weight": "الوزن الإجمالي", "tare_weight": "وزن الفارغ", "net_weight": "الوزن الصافي",
        "moisture": "نسبة الرطوبة %", "protein": "نسبة البروتين %", "impurities": "نسبة الشوائب %",
        "save_intake": "حفظ الاستلام", "example_vendor_1": "تجارة النور",
        "example_vendor_2": "شركة قمح الدلتا", "new_vendor": "عميل جديد", "edit_vendor": "تعديل العميل",
        "related_intake_optional": "استلام مرتبط (اختياري)", "not_linked": "غير مرتبط",
        "intake": "استلام", "initial_moisture": "الرطوبة الأولية %", "target_moisture": "الرطوبة المستهدفة %",
        "added_water": "الماء المضاف (لتر)", "tempering_hours": "ساعات الترطيب",
        "save_conditioning_log": "حفظ سجل الترطيب", "packing_line": "خط التعبئة",
        "packing_lines": "خطوط التعبئة", "product": "المنتج", "bag_size": "حجم الكيس (كجم)",
        "bag_count": "عدد الأكياس", "bag_weight": "وزن الكيس", "record_packing": "تسجيل التعبئة",
        "save_packing": "حفظ التعبئة", "new_packing_session": "جلسة تعبئة جديدة",
        "flour": "دقيق", "bran": "نخالة", "milling_lines": "خطوط الطحن",
        "milling_line": "خط الطحن", "wheat_used": "القمح المستخدم", "extraction_rate": "معدل الاستخلاص",
        "quantity": "الكمية", "from_date": "من تاريخ", "to_date": "إلى تاريخ",
        "generate_report": "إنشاء التقرير", "date": "التاريخ", "live_weighbridge": "الميزان المباشر",
        "current_weight": "الوزن الحالي", "weighbridge": "الميزان", "daily_capacity": "الطاقة اليومية",
        "system_status": "حالة النظام", "operational": "يعمل", "tons_day": "طن/يوم",
        "online": "متصل", "offline": "غير متصل", "kg": "كجم", "operator": "المشغل",
        "role": "الدور", "created_at": "تاريخ الإنشاء",
        # Packing production translations (Arabic)
        "packing_production": "إنتاج التعبئة", "live_packing_scale": "ميزان التعبئة المباشر",
        "checking": "جاري الفحص", "total_weight": "الوزن الإجمالي", "bags": "كيس",
        "record_production": "تسجيل الإنتاج", "product_type": "نوع المنتج",
        "select_product": "اختر المنتج", "flour_72": "دقيق ٧٢٪", "flour_82": "دقيق ٨٢٪",
        "semolina": "سميد", "fine_bran": "نخالة ناعمة", "coarse_bran": "نخالة خشنة",
        "auto_captured": "يتم التقاطه تلقائياً من الميزان", "calculated_auto": "يتم حسابه تلقائياً",
        "production_line": "خط الإنتاج", "line_1": "الخط ١", "line_2": "الخط ٢",
        "shift": "الوردية", "morning": "صباحية", "evening": "مسائية", "night": "ليلية",
        "operator_name": "اسم المشغل", "notes": "ملاحظات", "optional_notes": "ملاحظات اختيارية",
        "reset": "إعادة تعيين", "save_production": "حفظ الإنتاج",
        # Accounting - Toll Milling (Arabic)
        "accounting": "المحاسبة", "pricing_configuration": "إعدادات التسعير",
        "milling_fee": "رسوم الطحن", "coarse_bran_share": "حصة إيرادات النخالة الخشنة",
        "coarse_bran_price": "سعر النخالة الخشنة", "weighbridge_fee": "رسوم الميزان (العملاء الخارجيين)",
        "save_rates": "حفظ الأسعار", "rates_saved": "تم حفظ الأسعار بنجاح!",
        "revenue_sources": "مصادر الإيرادات", "revenue_source": "مصدر الإيراد",
        "revenue_breakdown": "تفصيل الإيرادات", "expense_breakdown": "تفصيل المصروفات",
        "monthly_trend": "الاتجاه الشهري", "profit_analysis": "تحليل الأرباح",
        "milled_today": "الطحن اليوم", "tons": "طن", "ton": "طن", "weighing": "وزنة",
        "this_month": "هذا الشهر", "add_other_revenue": "إضافة إيراد آخر",
        "revenue_description_placeholder": "مثال: إيجار معدات، رسوم استشارات",
        "milling_revenue": "إيرادات رسوم الطحن", "bran_revenue": "إيرادات النخالة الخشنة",
        "weighbridge_revenue": "إيرادات الميزان", "other_revenue": "إيرادات أخرى",
        "labor": "العمالة والرواتب", "wheat_transport": "نقل القمح",
        "bags_expense": "أكياس الدقيق والنخالة", "electricity": "كهرباء", "water": "مياه",
        "maintenance": "صيانة وإصلاحات", "select_category": "اختر الفئة...",
        "confirm_delete": "هل أنت متأكد من حذف هذا المصروف؟",
        "rate": "السعر", "amount": "المبلغ", "percentage": "النسبة",
        "category": "الفئة", "description": "الوصف", "actions": "الإجراءات",
        "apply": "تطبيق", "all": "الكل", "total": "الإجمالي", "add_expense": "إضافة مصروف",
        "print": "طباعة", "export_excel": "تصدير إلى إكسل", "profit": "الربح",
        "revenue": "الإيرادات", "expenses": "المصروفات", "net_profit": "صافي الربح",
        "total_revenue": "إجمالي الإيرادات", "total_expenses": "إجمالي المصروفات",
        "filters": "الفلاتر", "invoices": "فواتير", "price": "السعر",
        "customer": "العميل", "invoice_number": "رقم الفاتورة",
        # Maintenance System (Arabic)
        "maintenance_system": "الصيانة", "system": "النظام", "maintenance_schedule": "جدول الصيانة",
        "maintenance_history": "سجل الصيانة", "maintenance_logs": "سجلات الصيانة",
        "maintenance_tasks": "مهام الصيانة", "equipment": "المعدات",
        "equipment_registry": "سجل المعدات", "spare_parts": "قطع الغيار",
        "spare_parts_inventory": "مخزون قطع الغيار", "overdue": "متأخرة",
        "due_soon": "قريبة الموعد", "low_stock": "مخزون منخفض", "upcoming": "قادمة",
        "within_7_days": "خلال 7 أيام", "next_30_days": "خلال 30 يوم",
        "scheduled_maintenance": "الصيانة المجدولة", "add_schedule": "إضافة جدولة",
        "log": "تسجيل", "logged_successfully": "تم التسجيل بنجاح",
        "task": "المهمة", "task_description": "وصف المهمة",
        "performed_by": "تم بواسطة", "parts_used": "القطع المستخدمة",
        "parts_cost": "تكلفة القطع", "labor_hours": "ساعات العمل",
        "labor_cost": "تكلفة العمالة", "downtime": "وقت التوقف",
        "minutes": "دقيقة", "next_due": "الموعد القادم",
        "duration": "المدة", "complete": "إكمال",
        "log_type": "نوع السجل", "preventive": "صيانة وقائية",
        "breakdown": "عطل", "inspection": "فحص",
        "calibration": "معايرة", "records": "سجلات",
        "total_cost": "التكلفة الإجمالية", "total_downtime": "إجمالي وقت التوقف",
        "equipment_type": "نوع المعدة", "motor": "محرك", "conveyor": "سير ناقل",
        "critical": "حرج", "high": "عالي", "medium": "متوسط", "low": "منخفض",
        "code": "الكود", "type": "النوع", "location": "الموقع",
        "view_details": "عرض التفاصيل", "part_code": "كود القطعة",
        "part_name": "اسم القطعة", "min_stock": "الحد الأدنى", "unit_cost": "تكلفة الوحدة",
        "supplier": "المورد", "add_equipment": "إضافة معدة",
        "add_part": "إضافة قطعة", "adjust_stock": "تعديل المخزون",
        "ok": "جيد", "summary": "الملخص", "select": "اختر",
        "days": "أيام",
        # Stock Management (Arabic)
        "total_flour": "إجمالي الدقيق",
        "total_bran": "إجمالي النخالة", "total_bags": "إجمالي الأكياس",
        "items": "عنصر", "products_stock": "مخزون المنتجات",
        "stock_movements": "حركة المخزون", "low_stock_alerts": "تنبيهات نفاد المخزون",
        "current_stock": "المخزون الحالي", "recent_movements": "الحركات الأخيرة", "movement_type": "نوع الحركة",
        "stock_in": "إدخال", "stock_out": "إخراج",
        "adjustment": "تعديل", "balance": "الرصيد",
        "items_running_low": "أصناف قاربت على النفاد", "minimum_level": "الحد الأدنى",
        "deficit": "العجز", "restock": "إعادة تخزين",
        "all_stock_good": "جميع مستويات المخزون جيدة!",
        "stock_adjusted_successfully": "تم تعديل المخزون بنجاح",
        "minimum": "الحد الأدنى", "movement": "حركة",
        "after": "بعد", "before": "قبل",
        # Packing BX-3 (Arabic)
        "reset_session": "إعادة تعيين الجلسة",
        "bags_today": "الأكياس اليوم", "last_bag": "آخر كيس",
        "recent_bags": "الأكياس الأخيرة", "no_bags_yet": "لم يتم إكمال أي أكياس بعد",
        "underweight": "وزن ناقص", "overweight": "وزن زائد",
        "confirm_record_production": "حفظ هذه الدفعة الإنتاجية في قاعدة البيانات؟",
        "production_recorded": "تم تسجيل الإنتاج",
        "confirm_reset_session": "إعادة تعيين عداد الأكياس لجلسة جديدة؟",
        "session_reset": "تم إعادة تعيين الجلسة بنجاح"
    }
}


# ── Added keys: written as pairs so English and Arabic stay side by side ──
_PAIRS = {
    # missing keys used by dashboard.html / maintenance.html
    "today": ("Today", "اليوم"),
    "trucks": ("Trucks", "شاحنات"),
    "packed": ("Packed", "تمت تعبئته"),
    "production": ("Production", "الإنتاج"),
    "efficiency": ("Efficiency", "الكفاءة"),
    "priority": ("Priority", "الأولوية"),
    "status": ("Status", "الحالة"),
    "cost": ("Cost", "التكلفة"),
    "scheduled": ("Scheduled", "مجدولة"),
}

for _k, (_en, _ar) in _PAIRS.items():
    assert _k not in TRANSLATIONS["en"], f"duplicate translation key: {_k}"
    TRANSLATIONS["en"][_k] = _en
    TRANSLATIONS["ar"][_k] = _ar
_PAIRS = {
    # layout (base.html, login)
    "second_weighing": ("Second Weighing", "الوزنة الثانية"),
    "flour_sales_report": ("Flour Sales Report", "تقرير الدقيق"),
    "install_app": ("Install App", "تثبيت التطبيق"),
    "update_available": ("A new version is available. Reload now?", "يوجد تحديث جديد. هل تريد إعادة التحميل الآن؟"),
    "menu": ("Menu", "القائمة"),
    "login_required_fields": ("Username and password are required", "اسم المستخدم وكلمة المرور مطلوبان"),
    "invalid_credentials": ("Invalid username or password", "اسم المستخدم أو كلمة المرور غير صحيحة"),
    "login_failed": ("Login failed, please try again", "فشل تسجيل الدخول، حاول مرة أخرى"),
    "please_log_in": ("Please log in to access this page", "يرجى تسجيل الدخول للوصول إلى هذه الصفحة"),
    "access_denied_admin": ("Access denied. Admin privileges required.", "غير مسموح. هذه الصفحة للمسؤول فقط."),
    "access_denied_operator": ("Access denied. Not available for weighbridge operators.", "غير مسموح. هذه الصفحة غير متاحة لمشغلي الميزان."),
}
for _k, (_en, _ar) in _PAIRS.items():
    assert _k not in TRANSLATIONS["en"], f"duplicate translation key: {_k}"
    TRANSLATIONS["en"][_k] = _en
    TRANSLATIONS["ar"][_k] = _ar
_PAIRS = {
    # messages from app.py
    "first_weighing_saved": ("First weighing saved. The vehicle can leave.", "تم حفظ الوزنة الأولى. يمكن للسيارة المغادرة."),
    "second_weighing_saved": ("Second weighing saved.", "تم حفظ الوزنة الثانية بنجاح."),
    "intake_not_found": ("Intake entry not found", "لم يتم العثور على سجل الاستلام"),
    "receipt_not_found": ("Receipt not found", "لم يتم العثور على الإيصال"),
    "conditioning_saved": ("Conditioning logged.", "تم تسجيل الترطيب."),
    "error_saving": ("Error saving", "خطأ في الحفظ"),
    "vendor_added": ("Vendor added.", "تمت إضافة العميل."),
    "vendor_add_error": ("Error adding vendor", "خطأ في إضافة العميل"),
    "vendor_name_required": ("Vendor name is required", "اسم العميل مطلوب"),
    "vendor_updated": ("Vendor updated.", "تم تحديث العميل بنجاح."),
    "vendor_update_error": ("Error updating vendor", "خطأ في تحديث العميل"),
    "vendor_has_records": ("Can't delete this vendor: {count} weighing record(s) are linked to it", "لا يمكن حذف العميل: لديه {count} سجل وزنة مرتبط"),
    "vendor_deleted": ("Vendor deleted.", "تم حذف العميل بنجاح."),
    "vendor_delete_error": ("Error deleting vendor", "خطأ في حذف العميل"),
    "invoice_exists": ("This invoice number already exists for this day", "رقم الفاتورة موجود بالفعل لهذا اليوم"),
    "no_invoices_to_export": ("No invoices to export", "لا توجد فواتير للتصدير"),
    "stock_update_error": ("Error updating stock", "خطأ في تحديث المخزون"),
    "insufficient_stock": ("Insufficient stock", "الكمية في المخزون غير كافية"),
}
for _k, (_en, _ar) in _PAIRS.items():
    assert _k not in TRANSLATIONS["en"], f"duplicate translation key: {_k}"
    TRANSLATIONS["en"][_k] = _en
    TRANSLATIONS["ar"][_k] = _ar
_PAIRS = {
    # dashboard / packing machines
    "machine_bran_40": ("Bran 40kg (BX3)", "نخالة ٤٠ كجم (BX3)"),
    "machine_flour_bxf3": ("Flour 50kg (BXf3)", "دقيق ٥٠ كجم (BXf3)"),
    "machine_flour_bx30": ("Flour 50kg (BX30)", "دقيق ٥٠ كجم (BX30)"),
    "intake_vs_output": ("Intake vs. output (today)", "الاستلام مقابل الإنتاج (اليوم)"),
    "total_output": ("Total output (packing)", "إجمالي الإنتاج (التعبئة)"),
    "conversion_rate": ("Conversion rate", "معدل التحويل"),
    "database_connected": ("Database connected", "قاعدة البيانات متصلة"),
}
for _k, (_en, _ar) in _PAIRS.items():
    assert _k not in TRANSLATIONS["en"], f"duplicate translation key: {_k}"
    TRANSLATIONS["en"][_k] = _en
    TRANSLATIONS["ar"][_k] = _ar
_PAIRS = {
    # weighbridge_dashboard.html
    "weighbridge_station": ("Weighbridge Station", "محطة الميزان"),
    "welcome": ("Welcome", "مرحباً"),
    "wb_action_intake": ("Record a new truck intake", "تسجيل استلام شاحنة جديدة"),
    "wb_action_second": ("Complete a truck's weighing", "إكمال وزن الشاحنة"),
    "wb_action_history": ("View intake records", "عرض سجلات الاستلام"),
    "print_ticket": ("Print Ticket", "طباعة التذكرة"),
    "wb_action_print": ("Print the latest weighbridge ticket", "طباعة آخر تذكرة ميزان"),
    "todays_trucks": ("Today's trucks", "شاحنات اليوم"),
    "todays_tonnage": ("Today's tonnage", "حمولة اليوم"),
    "average_load": ("Average load", "متوسط الحمولة"),
    "last_truck": ("Last truck", "آخر شاحنة"),
}
for _k, (_en, _ar) in _PAIRS.items():
    assert _k not in TRANSLATIONS["en"], f"duplicate translation key: {_k}"
    TRANSLATIONS["en"][_k] = _en
    TRANSLATIONS["ar"][_k] = _ar
_PAIRS = {
    # intake.html
    "load_template": ("Load saved details", "تحميل بيانات محفوظة"),
    "select_template": ("-- Choose --", "-- اختر --"),
    "last_entry": ("Last entry", "آخر إدخال"),
    "first_weighing": ("First Weighing", "الوزنة الأولى"),
    "select_vendor": ("-- Select vendor --", "-- اختر العميل --"),
    "movement_direction": ("Direction", "النوعية"),
    "outgoing": ("Outgoing", "صادر"),
    "incoming": ("Incoming", "وارد"),
    "carrier": ("Carrier", "اسم المشغل"),
    "driver": ("Driver", "السائق"),
    "truck_placeholder": ("e.g. 122, ABC-123", "مثال: ١٢٢، أ ب ج ١٢٣"),
    "trailer_number": ("Trailer number", "رقم المقطورة"),
    "trailer_placeholder": ("e.g. T-456", "مثال: T-456"),
    "governorate": ("Governorate", "المحافظة"),
    "governorate_placeholder": ("e.g. Cairo, Giza", "مثال: القاهرة، الجيزة"),
    "load": ("Load", "الحمولة"),
    "load_placeholder": ("e.g. Full, Partial", "مثال: كاملة، جزئية"),
    "from_scale": ("from scale", "من الميزان"),
    "first_weight": ("First weight", "الوزنة الأولى"),
    "capture_weight": ("Capture Weight", "التقاط الوزن"),
    "weight_captured": ("Weight captured", "تم التقاط الوزن"),
    "save_as_template": ("Save details", "حفظ البيانات"),
    "clear_form": ("Clear", "مسح"),
    "no_weight_detected": ("No weight detected. Place the vehicle on the scale.", "لا يوجد وزن. ضع السيارة على الميزان."),
    "template_saved": ("Details saved. They'll carry over to the second weighing.", "تم حفظ البيانات وسيتم نقلها للوزنة الثانية."),
    "no_template": ("No saved details found.", "لا توجد بيانات محفوظة."),
    "confirm_clear_form": ("Clear all fields?", "مسح جميع الحقول؟"),
    "capture_before_save": ("Capture the weight from the scale before saving.", "التقط الوزن من الميزان قبل الحفظ."),
}
for _k, (_en, _ar) in _PAIRS.items():
    assert _k not in TRANSLATIONS["en"], f"duplicate translation key: {_k}"
    TRANSLATIONS["en"][_k] = _en
    TRANSLATIONS["ar"][_k] = _ar
_PAIRS = {
    # second_weighing.html
    "load_pending_weighing": ("Choose a pending first weighing", "اختر وزنة أولى معلقة"),
    "select_pending_weighing": ("-- Select a pending weighing --", "-- اختر الوزنة المعلقة --"),
    "no_pending_weighings": ("No pending weighings. All entries are complete.", "لا توجد وزنات معلقة. جميع السجلات مكتملة."),
    "weight_data": ("Weight data", "بيانات الوزن"),
    "client_data": ("Client data", "بيانات العميل"),
    "marine": ("Marine", "البحرية"),
    "second_weight": ("Second weight", "الوزنة الثانية"),
    "num_sacks": ("Number of sacks", "عدد الأشولة"),
    "sack_weight": ("Weight per sack", "وزن الشوال"),
    "total_sacks_weight": ("Total sacks weight", "إجمالي الوزن"),
    "code_weight": ("Code weight", "كود الوزن"),
    "code_difference": ("Code (difference)", "كود"),
    "receiver_name": ("Receiver name", "اسم المستلم"),
    "error_loading_data": ("Error loading data", "خطأ في تحميل البيانات"),
    "select_pending_first": ("Choose the pending first weighing before saving.", "اختر الوزنة الأولى المعلقة قبل الحفظ."),
    "weight_negative": ("Weight can't be negative.", "الوزن لا يمكن أن يكون سالباً."),
}
for _k, (_en, _ar) in _PAIRS.items():
    assert _k not in TRANSLATIONS["en"], f"duplicate translation key: {_k}"
    TRANSLATIONS["en"][_k] = _en
    TRANSLATIONS["ar"][_k] = _ar
_PAIRS = {
    # intake_history.html (+ shared list/table words)
    "intake_history_sub": ("All wheat intake records", "جميع سجلات استلام القمح"),
    "total_records": ("Total records", "إجمالي السجلات"),
    "total_net_weight": ("Total net weight", "إجمالي الوزن الصافي"),
    "pending": ("Pending", "معلقة"),
    "completed": ("Completed", "مكتملة"),
    "search_filters": ("Search & filters", "البحث والفلترة"),
    "search": ("Search", "بحث"),
    "search_intake_placeholder": ("Truck number, driver, governorate…", "رقم السيارة، السائق، المحافظة…"),
    "clear_filters": ("Clear filters", "مسح الفلترة"),
    "new_intake": ("New intake", "وزنة جديدة"),
    "delete_selected": ("Delete selected", "حذف المحدد"),
    "rows": ("rows", "صفوف"),
    "select_all": ("Select all", "تحديد الكل"),
    "view": ("View", "عرض"),
    "no_records": ("No records yet", "لا توجد سجلات"),
    "no_records_hint": ("Start by adding the first weighing", "ابدأ بإضافة أول وزنة"),
    "previous": ("Previous", "السابق"),
    "next": ("Next", "التالي"),
    "page": ("Page", "صفحة"),
    "confirm_delete_record": ("Delete this record? This can't be undone.", "هل أنت متأكد من حذف هذا السجل؟ لا يمكن التراجع عن ذلك."),
    "record_deleted": ("Record deleted.", "تم حذف السجل بنجاح."),
    "delete_failed": ("Delete failed", "فشل الحذف"),
    "select_records_to_delete": ("Select records to delete first.", "الرجاء تحديد سجلات للحذف."),
    "confirm_delete_records": ("Delete {n} record(s)? This can't be undone.", "هل أنت متأكد من حذف {n} سجل؟ لا يمكن التراجع عن ذلك."),
    "deleting": ("Deleting…", "جاري الحذف…"),
    "records_deleted": ("{n} record(s) deleted.", "تم حذف {n} سجل بنجاح."),
    "records_deleted_partial": ("Deleted: {n}. Failed: {f}.", "تم حذف {n} سجل، وفشل حذف {f} سجل."),
}
for _k, (_en, _ar) in _PAIRS.items():
    assert _k not in TRANSLATIONS["en"], f"duplicate translation key: {_k}"
    TRANSLATIONS["en"][_k] = _en
    TRANSLATIONS["ar"][_k] = _ar
_PAIRS = {
    # stock.html
    "add_item": ("Add item", "إضافة صنف"),
    "edit_item": ("Edit item", "تعديل الصنف"),
    "total_items": ("Total items", "إجمالي الأصناف"),
    "total_value": ("Total value", "إجمالي القيمة"),
    "categories": ("Categories", "الفئات"),
    "items_title": ("Items", "الأصناف"),
    "search_item": ("Search items…", "بحث عن صنف…"),
    "item_name": ("Item name", "اسم الصنف"),
    "item": ("Item", "الصنف"),
    "unit": ("Unit", "الوحدة"),
    "loading": ("Loading…", "جاري التحميل…"),
    "balance_before": ("Balance before", "الرصيد قبل"),
    "balance_after": ("Balance after", "الرصيد بعد"),
    "user": ("User", "المستخدم"),
    "choose_period": ("Choose a date range", "اختر فترة زمنية"),
    "currency": ("EGP", "ج.م"),
    "location_placeholder": ("e.g. Shelf A1", "مثال: رف A1"),
    "set_quantity": ("Set quantity", "تحديد الكمية"),
    "adjust_reason": ("Reason for the change", "سبب التعديل"),
    "no_items": ("No items", "لا توجد أصناف"),
    "item_name_required": ("Item name is required", "اسم الصنف مطلوب"),
    "quantity_positive": ("Quantity must be greater than zero", "الكمية يجب أن تكون أكبر من صفر"),
    "confirm_delete_item": ("Delete \"{name}\" and its movement history?", "هل أنت متأكد من حذف \"{name}\" وسجل حركته؟"),
    "no_movements": ("No movements in this period", "لا توجد حركات في هذه الفترة"),
    "cat_bags": ("Bags", "أكياس"),
    "cat_other": ("Other", "أخرى"),
    "unit_pcs": ("pcs", "قطعة"),
    "unit_liter": ("L", "لتر"),
    "unit_meter": ("m", "متر"),
    "unit_box": ("box", "علبة"),
    "unit_carton": ("carton", "كرتونة"),
}
for _k, (_en, _ar) in _PAIRS.items():
    assert _k not in TRANSLATIONS["en"], f"duplicate translation key: {_k}"
    TRANSLATIONS["en"][_k] = _en
    TRANSLATIONS["ar"][_k] = _ar
_PAIRS = {
    # vendors.html
    "vendors_count": ("vendors", "عميل"),
    "phone": ("Phone", "رقم الهاتف"),
    "add_vendor": ("Add vendor", "إضافة عميل"),
    "vendors_list": ("Vendors list", "قائمة العملاء"),
    "search_vendor": ("Search vendors…", "بحث عن عميل…"),
    "confirm_delete_vendor": ("Delete this vendor?", "هل أنت متأكد من حذف هذا العميل؟"),
    "no_vendors": ("No vendors yet", "لا يوجد عملاء حتى الآن"),
    "no_vendors_hint": ("Add the first vendor with the form above", "أضف أول عميل باستخدام النموذج أعلاه"),
}
for _k, (_en, _ar) in _PAIRS.items():
    assert _k not in TRANSLATIONS["en"], f"duplicate translation key: {_k}"
    TRANSLATIONS["en"][_k] = _en
    TRANSLATIONS["ar"][_k] = _ar
_PAIRS = {
    # flour_sales.html
    "flour_sales_daily": ("Daily Flour Sales", "مبيعات الدقيق اليومية"),
    "settings": ("Settings", "الإعدادات"),
    "formula_settings": ("Formula settings", "إعدادات الحسابات"),
    "fs_bran_kg_per_sack": ("Fine bran per sack (kg)", "معامل النخالة الناعمة (كجم لكل شكارة)"),
    "fs_bran_price_per_sack": ("Fine bran price per sack (EGP)", "سعر النخالة الناعمة (جنيه لكل شكارة)"),
    "fs_extra_bran_rate": ("Extra bran rate (235 × rate / 1000)", "سعر النخالة الإضافية (235 × ؟ / 1000)"),
    "fs_default": ("Default", "الافتراضي"),
    "fs_empties_by_qty": ("Fine bran empties (EGP) by bran quantity:", "فوارغ النخالة الناعمة (جنيه) حسب الكمية:"),
    "less_than": ("Less than", "أقل من"),
    "above_all": ("Above all of the above", "أكثر من كل ما سبق"),
    "save_settings": ("Save settings", "حفظ الإعدادات"),
    "restore_defaults": ("Restore defaults", "استعادة الافتراضي"),
    "fs_invoice_count": ("Invoices", "عدد الفواتير"),
    "fs_total_sacks": ("Total sacks", "إجمالي الشكاير"),
    "fs_fine_bran_kg": ("Fine bran (kg)", "نخالة ناعمة (كجم)"),
    "fs_bran_value": ("Bran value (EGP)", "قيمة النخالة (جنيه)"),
    "fs_extra_bran_value": ("Extra bran value", "ق. النخالة الإضافية"),
    "fs_empties": ("Empties (EGP)", "الفوارغ (جنيه)"),
    "fs_total": ("Total (EGP)", "الإجمالي (جنيه)"),
    "fs_load": ("Load", "الحمولة"),
    "fs_due": ("Amount due", "المستحق"),
    "add_invoice": ("Add invoice", "إضافة فاتورة"),
    "fs_flour_sacks": ("Flour (sacks)", "كمية الدقيق (شكارة)"),
    "invoices_title": ("Invoices", "الفواتير"),
    "delete_all": ("Delete all", "حذف الكل"),
    "fs_col_flour_sacks": ("Flour (sacks)", "كمية الدقيق بالشكارة"),
    "fs_col_flour_value": ("Flour value", "قيمة الدقيق"),
    "fs_col_bran_kg": ("Fine bran (kg)", "كمية النخالة الناعمة بالكيلو جرام"),
    "fs_col_bran_value": ("Fine bran value (EGP)", "قيمة النخالة الناعمة بالجنيه"),
    "fs_col_extra_kg": ("Extra fine bran (kg)", "ك. النخالة الناعمة الإضافي"),
    "fs_col_extra_value": ("Extra fine bran value", "ق. النخالة الناعمة الإضافي"),
    "fs_col_empties": ("Bran empties (EGP)", "فوارغ النخالة الناعمة بالجنيه"),
    "fs_col_service": ("Supply service (EGP)", "الخدمة التموينية بالجنيه"),
    "fs_col_union": ("Union fee (EGP)", "النقابة بالجنيه"),
    "no_invoices": ("No invoices yet. Add one with the form above.", "لا توجد فواتير. أضف فاتورة بالنموذج أعلاه."),
    "fs_formula_hint": ("Bran (kg) = sacks × {kg} · Bran value = sacks × {price} · Empties depend on bran kg", "النخالة (كجم) = شكاير × {kg} · قيمة النخالة = شكاير × {price} · الفوارغ تبعاً لكمية النخالة"),
    "fs_settings_saved": ("Settings saved. They apply to new invoices only, not ones already saved.", "تم حفظ الإعدادات. ستُطبق على الفواتير الجديدة فقط وليس على المحفوظة سابقاً."),
    "confirm_restore_defaults": ("Restore the default settings?", "استعادة الإعدادات الافتراضية؟"),
    "fs_enter_invoice_number": ("Enter the invoice number", "الرجاء إدخال رقم الفاتورة"),
    "fs_enter_sacks": ("Enter the number of flour sacks", "الرجاء إدخال كمية الدقيق"),
    "confirm_delete_invoice": ("Delete this invoice?", "حذف هذه الفاتورة؟"),
    "confirm_delete_all_invoices": ("Delete all invoices for this day?", "حذف كل فواتير هذا اليوم؟"),
}
for _k, (_en, _ar) in _PAIRS.items():
    assert _k not in TRANSLATIONS["en"], f"duplicate translation key: {_k}"
    TRANSLATIONS["en"][_k] = _en
    TRANSLATIONS["ar"][_k] = _ar
_PAIRS = {
    "no_sales_in_period": ("No sales in this period", "لا توجد مبيعات في هذه الفترة"),
}
for _k, (_en, _ar) in _PAIRS.items():
    assert _k not in TRANSLATIONS["en"], f"duplicate translation key: {_k}"
    TRANSLATIONS["en"][_k] = _en
    TRANSLATIONS["ar"][_k] = _ar
_PAIRS = {
    # packing.html
    "machine": ("Machine", "الماكينة"),
    "all_machines": ("All machines", "جميع الماكينات"),
    "generate_pdf": ("Generate PDF", "إنشاء PDF"),
    "this_week": ("This week", "هذا الأسبوع"),
    "reset_all_machines": ("Reset all machines", "إعادة تعيين كل الماكينات"),
    "average": ("Average", "المتوسط"),
    "state_empty": ("Empty", "فارغ"),
    "state_filling": ("Filling", "جاري التعبئة"),
    "state_stable": ("Stable", "مستقر"),
    "reset_this_line": ("Reset this line", "إعادة تعيين هذا الخط"),
    "weight": ("Weight", "الوزن"),
    "time": ("Time", "الوقت"),
    "confirm_reset_machine": ("Reset the bag counter for {name}?", "إعادة تعيين عداد الأكياس لـ {name}؟"),
    "machine_reset_done": ("{name} reset.", "تمت إعادة تعيين {name}."),
    "confirm_reset_all": ("Reset the counters on ALL machines?", "إعادة تعيين العدادات لكل الماكينات؟"),
    "all_machines_reset": ("All machines reset.", "تمت إعادة تعيين كل الماكينات."),
    "select_both_dates": ("Choose both a start and an end date", "الرجاء اختيار تاريخ البداية والنهاية"),
    "end_before_start": ("The end date must be after the start date", "تاريخ النهاية يجب أن يكون بعد تاريخ البداية"),
}
for _k, (_en, _ar) in _PAIRS.items():
    assert _k not in TRANSLATIONS["en"], f"duplicate translation key: {_k}"
    TRANSLATIONS["en"][_k] = _en
    TRANSLATIONS["ar"][_k] = _ar
_PAIRS = {
    # accounting / maintenance
    "expense_category_placeholder": ("e.g. Salaries, Utilities, Maintenance…", "مثال: رواتب، مرافق، صيانة…"),
    "confirm_delete_revenue": ("Delete this revenue entry?", "هل أنت متأكد من حذف هذا الإيراد؟"),
    "no_revenue_data": ("No revenue data", "لا توجد بيانات إيرادات"),
    "no_expense_data": ("No expense data", "لا توجد بيانات مصروفات"),
    "feature_not_available": ("This feature isn't available yet.", "هذه الميزة غير متاحة بعد."),
    "enter_whole_number": ("Enter a whole number, e.g. 5 or -3", "أدخل رقماً صحيحاً، مثال: 5 أو -3"),
}
for _k, (_en, _ar) in _PAIRS.items():
    assert _k not in TRANSLATIONS["en"], f"duplicate translation key: {_k}"
    TRANSLATIONS["en"][_k] = _en
    TRANSLATIONS["ar"][_k] = _ar
_PAIRS = {
    # front.html
    "tagline": ("Mill management system", "نظام إدارة المطحن"),
    "analytics": ("Analytics", "التحليلات"),
    "monitoring": ("Monitoring", "مراقبة"),
}
for _k, (_en, _ar) in _PAIRS.items():
    assert _k not in TRANSLATIONS["en"], f"duplicate translation key: {_k}"
    TRANSLATIONS["en"][_k] = _en
    TRANSLATIONS["ar"][_k] = _ar
_PAIRS = {
    # reports.html hub
    "report_intake_sub": ("Filter, print or export truck weighings", "فلترة وطباعة وتصدير وزنات الشاحنات"),
    "report_packing_sub": ("PDF report of bags packed by date and machine", "تقرير PDF للأكياس حسب التاريخ والماكينة"),
    "report_flour_sub": ("Daily flour sales totals for any period", "إجماليات مبيعات الدقيق اليومية لأي فترة"),
    "report_accounting_sub": ("Revenue, expenses and profit", "الإيرادات والمصروفات والأرباح"),
    "report_stock_sub": ("Items, low stock and stock movements", "الأصناف والمخزون المنخفض وحركة المخزون"),
    "report_conditioning_sub": ("Moisture and tempering logs", "سجلات الرطوبة والترطيب"),
}
for _k, (_en, _ar) in _PAIRS.items():
    assert _k not in TRANSLATIONS["en"], f"duplicate translation key: {_k}"
    TRANSLATIONS["en"][_k] = _en
    TRANSLATIONS["ar"][_k] = _ar
_PAIRS = {
    # test mode (admins)
    "test_mode": ("Test mode", "وضع الاختبار"),
    "on": ("On", "مفعّل"),
    "off": ("Off", "متوقف"),
    "turn_off": ("Turn off", "إيقاف"),
    "test_mode_banner": ("Test mode is on: intakes you save now are marked TEST and left out of all totals.", "وضع الاختبار مفعّل: الوزنات التي تحفظها الآن تُعلَّم كاختبار ولا تدخل في أي إجماليات."),
    "test_badge": ("TEST", "اختبار"),
    "test_mode_zero_hint": ("Test mode: you can type the weight by hand or save with 0 kg.", "وضع الاختبار: يمكنك كتابة الوزن يدويًا أو الحفظ بوزن 0 كجم."),
    "test_mode_help": ("Turn test mode on from the sidebar to try weighings (0 kg allowed). Test records are marked TEST, kept out of totals, and can be removed here.", "فعّل وضع الاختبار من القائمة الجانبية لتجربة الوزن (يُسمح بوزن 0). سجلات الاختبار تُعلَّم ولا تدخل في الإجماليات، ويمكن حذفها من هنا."),
    "delete_test_records": ("Delete all test records", "حذف كل سجلات الاختبار"),
    "confirm_delete_test_records": ("Delete every intake saved in test mode? Real records are not affected.", "حذف كل الوزنات المحفوظة في وضع الاختبار؟ السجلات الحقيقية لن تتأثر."),
    "test_records_deleted": ("Deleted {count} test record(s).", "تم حذف {count} سجل اختبار."),
}
for _k, (_en, _ar) in _PAIRS.items():
    assert _k not in TRANSLATIONS["en"], f"duplicate translation key: {_k}"
    TRANSLATIONS["en"][_k] = _en
    TRANSLATIONS["ar"][_k] = _ar
_PAIRS = {
    "save_and_print": ("Save & print", "حفظ وطباعة"),
}
for _k, (_en, _ar) in _PAIRS.items():
    assert _k not in TRANSLATIONS["en"], f"duplicate translation key: {_k}"
    TRANSLATIONS["en"][_k] = _en
    TRANSLATIONS["ar"][_k] = _ar
_PAIRS = {
    # admin panel
    "admin_data": ("Data", "البيانات"),
    "admin_data_help": ("Open a table to search, add, edit or delete its records. Every change is recorded below.", "افتح أي جدول للبحث في سجلاته أو إضافتها أو تعديلها أو حذفها. كل تغيير يُسجَّل في الأسفل."),
    "sec_weighbridge": ("Weighbridge", "الميزان"),
    "sec_stock": ("Stock", "المخزون"),
    "sec_sales": ("Sales & accounting", "المبيعات والحسابات"),
    "sec_packing": ("Packing", "التعبئة"),
    "sec_maintenance": ("Maintenance", "الصيانة"),
    "add_record": ("Add record", "إضافة سجل"),
    "edit_record": ("Edit record", "تعديل سجل"),
    "new_record": ("New record", "سجل جديد"),
    "back_to_admin": ("Admin panel", "لوحة الإدارة"),
    "back_to_list": ("Back to list", "العودة للقائمة"),
    "export_csv": ("Export CSV", "تصدير CSV"),
    "clear": ("Clear", "مسح"),
    "page_of": ("Page {page} of {pages}", "صفحة {page} من {pages}"),
    "saved_successfully": ("Saved.", "تم الحفظ."),
    "deleted_successfully": ("Deleted.", "تم الحذف."),
    "error_deleting": ("Could not delete", "تعذّر الحذف"),
    "read_only_field": ("set automatically", "يُحسب تلقائيًا"),
    "recent_changes": ("Recent changes", "آخر التغييرات"),
    "no_changes_yet": ("No changes yet.", "لا توجد تغييرات بعد."),
    "act_add": ("added", "أضاف"),
    "act_edit": ("edited", "عدّل"),
    "act_delete": ("deleted", "حذف"),
    "users_title": ("Users", "المستخدمون"),
    "add_user": ("Add user", "إضافة مستخدم"),
    "new_password": ("New password", "كلمة مرور جديدة"),
    "set_password": ("Set password", "تعيين كلمة المرور"),
    "role_ADMIN": ("Admin", "مدير"),
    "role_USER": ("User", "مستخدم"),
    "role_OPERATOR": ("Weighbridge operator", "مشغل الميزان"),
    "you": ("you", "أنت"),
    "user_add_invalid": ("Enter a username, a password of at least 4 characters, and a role.", "أدخل اسم مستخدم وكلمة مرور لا تقل عن 4 أحرف ودورًا."),
    "username_taken": ("That username already exists.", "اسم المستخدم موجود بالفعل."),
    "cannot_remove_own_admin": ("You can't remove your own admin access or the last admin.", "لا يمكنك إزالة صلاحية المدير عن نفسك أو عن آخر مدير."),
    "confirm_delete_user": ("Delete this user? They will no longer be able to log in.", "حذف هذا المستخدم؟ لن يتمكن من تسجيل الدخول بعد ذلك."),
    "admin_sync_note": ("Make admin changes on the main (local) computer, so the hourly sync carries them to Railway.", "أجرِ تعديلات الإدارة على الكمبيوتر الرئيسي (المحلي) حتى تنقلها المزامنة كل ساعة إلى Railway."),
    # table names
    "tbl_intake": ("Weighings (intake)", "الوزنات (الاستلام)"),
    "tbl_vendors": ("Customers / vendors", "العملاء"),
    "tbl_stock": ("Flour & bran stock", "مخزون الدقيق والردة"),
    "tbl_stock_products": ("Stock items", "أصناف المخزون"),
    "tbl_stock_movements": ("Stock movements", "حركات المخزون"),
    "tbl_flour_sales": ("Flour sales", "مبيعات الدقيق"),
    "tbl_flour_sales_settings": ("Flour sales settings", "إعدادات مبيعات الدقيق"),
    "tbl_accounting_revenue": ("Revenue", "الإيرادات"),
    "tbl_accounting_expenses": ("Expenses", "المصروفات"),
    "tbl_accounting_config": ("Accounting rates", "أسعار الحسابات"),
    "tbl_packing": ("Packing records", "سجلات التعبئة"),
    "tbl_packing_bags": ("Packed bags", "الأكياس المعبأة"),
    "tbl_packing_data": ("Packing scale readings", "قراءات ميزان التعبئة"),
    "tbl_bag_sizes": ("Bag sizes", "أحجام الأكياس"),
    "tbl_equipment": ("Equipment", "المعدات"),
    "tbl_equipment_meters": ("Equipment hour meters", "عدادات ساعات المعدات"),
    "tbl_maintenance_schedule": ("Maintenance schedule", "جدول الصيانة"),
    "tbl_maintenance_logs": ("Maintenance log", "سجل الصيانة"),
    "tbl_spare_parts": ("Spare parts", "قطع الغيار"),
    "tbl_users": ("Users", "المستخدمون"),
    # column names (only those without an existing key)
    "col_id": ("#", "#"),
    "col_product_id": ("Item", "الصنف"),
    "col_movement_date": ("Date", "التاريخ"),
    "col_movement_time": ("Time", "الوقت"),
    "col_reference_type": ("Reference type", "نوع المرجع"),
    "col_reference_id": ("Reference #", "رقم المرجع"),
    "col_created_by": ("Created by", "بواسطة"),
    "col_vendor_id": ("Customer", "العميل"),
    "col_captured_by": ("Weighed by", "وزن بواسطة"),
    "col_captured_at": ("Weighed at", "وقت الوزن"),
    "col_wheat_type": ("Wheat type", "نوع القمح"),
    "col_carrier_name": ("Carrier", "الناقل"),
    "col_load_type": ("Load type", "نوع الحمولة"),
    "col_driver_name": ("Driver", "السائق"),
    "col_quality": ("Quality", "الجودة"),
    "col_bags_count": ("Bags count", "عدد الأكياس"),
    "col_impurities_weight": ("Impurities weight", "وزن الشوائب"),
    "col_operator2": ("Second operator", "المشغل الثاني"),
    "col_fine_bran_given": ("First weight", "الوزن الأول"),
    "col_num_bags": ("Number of sacks", "عدد الشكاير"),
    "col_difference": ("Code (difference)", "كود"),
    "col_updated_at": ("Updated at", "آخر تحديث"),
    "col_is_test": ("Test record", "سجل اختبار"),
    "col_equipment_id": ("Equipment", "المعدة"),
    "col_task_name": ("Task", "المهمة"),
    "col_frequency_type": ("Frequency unit", "وحدة التكرار"),
    "col_frequency_value": ("Every", "كل"),
    "col_last_performed_date": ("Last done", "آخر تنفيذ"),
    "col_last_performed_hours": ("Last done (hours)", "آخر تنفيذ (ساعات)"),
    "col_next_due_date": ("Next due", "الموعد القادم"),
    "col_next_due_hours": ("Next due (hours)", "الموعد القادم (ساعات)"),
    "col_estimated_duration_minutes": ("Estimated minutes", "المدة المتوقعة (دقائق)"),
    "col_required_parts": ("Required parts", "القطع المطلوبة"),
    "col_is_active": ("Active", "نشط"),
    "col_bag_size_kg": ("Bag size (kg)", "حجم الكيس (كجم)"),
    "col_fine_bran_per_bag": ("Fine bran per bag", "الردة الناعمة لكل كيس"),
    "col_reading_date": ("Reading date", "تاريخ القراءة"),
    "col_reading_time": ("Reading time", "وقت القراءة"),
    "col_hours_reading": ("Hours reading", "قراءة الساعات"),
    "col_recorded_by": ("Recorded by", "سجل بواسطة"),
    "col_name": ("Name", "الاسم"),
    "col_part_category": ("Category", "الفئة"),
    "col_compatible_equipment": ("Compatible equipment", "المعدات المتوافقة"),
    "col_quantity_in_stock": ("In stock", "المتوفر"),
    "col_minimum_stock_level": ("Minimum level", "الحد الأدنى"),
    "col_supplier_name": ("Supplier", "المورد"),
    "col_supplier_contact": ("Supplier contact", "تواصل المورد"),
    "col_last_ordered_date": ("Last ordered", "آخر طلب"),
    "col_schedule_id": ("Schedule task", "مهمة الجدول"),
    "col_performed_date": ("Date done", "تاريخ التنفيذ"),
    "col_performed_time": ("Time done", "وقت التنفيذ"),
    "col_downtime_minutes": ("Downtime (minutes)", "التوقف (دقائق)"),
    "col_next_action": ("Next action", "الإجراء التالي"),
    "col_equipment_code": ("Code", "الكود"),
    "col_equipment_name": ("Name", "الاسم"),
    "col_manufacturer": ("Manufacturer", "الشركة المصنعة"),
    "col_model_number": ("Model", "الموديل"),
    "col_serial_number": ("Serial number", "الرقم التسلسلي"),
    "col_installation_date": ("Installed on", "تاريخ التركيب"),
    "col_warranty_expiry": ("Warranty until", "الضمان حتى"),
    "col_bran_kg_per_bag": ("Bran kg per bag", "كجم ردة لكل كيس"),
    "col_bran_price": ("Bran price", "سعر الردة"),
    "col_extra_bran_rate": ("Extra bran rate", "سعر الردة الإضافية"),
    "col_sale_date": ("Date", "التاريخ"),
    "col_invoice_num": ("Invoice #", "رقم الفاتورة"),
    "col_flour_val": ("Flour value", "قيمة الدقيق"),
    "col_bran_kg": ("Bran (kg)", "الردة (كجم)"),
    "col_bran_val": ("Bran value", "قيمة الردة"),
    "col_extra_bran_kg": ("Extra bran (kg)", "ردة إضافية (كجم)"),
    "col_extra_bran_val": ("Extra bran value", "قيمة الردة الإضافية"),
    "col_empties": ("Empties", "الفوارغ"),
    "col_service": ("Service", "الخدمة"),
    "col_union_fee": ("Union fee", "رسم الاتحاد"),
    "col_config_key": ("Setting", "الإعداد"),
    "col_config_value": ("Value", "القيمة"),
    "col_updated_by": ("Updated by", "حدّث بواسطة"),
    "col_quantity_kg": ("Quantity (kg)", "الكمية (كجم)"),
    "col_bag_date": ("Date", "التاريخ"),
    "col_machine_name": ("Machine", "الماكينة"),
    "col_bag_number": ("Bag #", "رقم الكيس"),
    "col_machine_id": ("Machine ID", "رقم الماكينة"),
    "col_weight_kg": ("Weight (kg)", "الوزن (كجم)"),
    "col_packed_at": ("Packed at", "وقت التعبئة"),
    "col_packed_date": ("Date", "التاريخ"),
    "col_source_type": ("Source", "المصدر"),
    "col_product_code": ("Code", "الكود"),
    "col_product_name": ("Name", "الاسم"),
    "col_min_level": ("Minimum level", "الحد الأدنى"),
    "col_max_level": ("Maximum level", "الحد الأقصى"),
}
for _i in range(1, 7):
    _PAIRS[f"col_e{_i}_limit"] = (f"Tier {_i} limit", f"حد الشريحة {_i}")
    _PAIRS[f"col_e{_i}_val"] = (f"Tier {_i} value", f"قيمة الشريحة {_i}")
for _k, (_en, _ar) in _PAIRS.items():
    assert _k not in TRANSLATIONS["en"], f"duplicate translation key: {_k}"
    TRANSLATIONS["en"][_k] = _en
    TRANSLATIONS["ar"][_k] = _ar
