# 🛫 AI Aviation Systems Agent - CEO Level

وكيل ذكي متخصص في أنظمة الطيران بمستوى خبرة CEO، يدعم إنشاء وتعديل وإلغاء الحجوزات الجوية.

## ✨ المميزات الرئيسية

### 🎯 الوظائف الأساسية
- **إنشاء حجوزات جديدة** - مع دعم درجات السفر المختلفة
- **تعديل الحجوزات** - تغيير درجة السفر، الوجبات، البيانات الشخصية
- **إلغاء الحجوزات** - مع حساب رسوم الإلغاء تلقائياً
- **بحث وعرض الحجوزات** - حسب البريد الإلكتروني أو الحالة

### 📊 لوحة تحكم CEO
- مؤشرات مالية شاملة (الإيرادات، عدد الحجوزات)
- رؤى استراتيجية للسوق
- حالة الامتثال للأنظمة الدولية (IATA, ICAO, GDPR)

### ✈️ قاعدة معرفة طيران متكاملة
- 10 خطوط جوية رئيسية
- 10 مطارات دولية
- 6 أنواع طائرات
- أنظمة الأسعار الديناميكية

## 🚀 التثبيت والاستخدام

### المتطلبات
```bash
Python 3.7+
```

لا توجد مكتبات خارجية مطلقة - يستخدم فقط المكتبات القياسية!

### التشغيل السريع
```bash
python3 aviation_ai_agent.py
```

## 📖 أمثلة الاستخدام

### 1️⃣ إنشاء وكيل جديد
```python
from aviation_ai_agent import AIAviationAgent

agent = AIAviationAgent()
```

### 2️⃣ إنشاء حجز جديد
```python
passenger_data = {
    "first_name": "أحمد",
    "last_name": "محمد",
    "passport_number": "A12345678",
    "nationality": "Egyptian",
    "date_of_birth": "1985-06-15",
    "email": "ahmed@email.com",
    "phone": "+201234567890"
}

result = agent.create_booking(
    passenger_data=passenger_data,
    flight_numbers=["MS777"],
    cabin_class="business",  # economy, business, first_class, premium_economy
    meal_preference="vegetarian",
    special_requests="Wheelchair assistance"
)

print(result['booking_id'])
print(result['total_amount'])
```

### 3️⃣ تعديل حجز موجود
```python
modifications = {
    "meal_preference": "kosher",
    "cabin_class": "first_class",
    "email": "newemail@example.com"
}

result = agent.modify_booking("BKG12345678", modifications)
print(result['modified_fields'])
```

### 4️⃣ إلغاء حجز
```python
result = agent.cancel_booking("BKG12345678", "Change of plans")
print(f"Refund: ${result['refund_amount']}")
print(f"Cancellation Fee: ${result['cancellation_fee']}")
```

### 5️⃣ عرض تفاصيل الحجز
```python
booking = agent.get_booking("BKG12345678")
print(booking['booking'])
```

### 6️⃣ لوحة تحكم CEO
```python
dashboard = agent.get_ceo_dashboard()
print(dashboard['financial_metrics'])
print(dashboard['strategic_insights'])
```

### 7️⃣ جدول الرحلات
```python
flights = agent.get_flight_schedule(departure="CAI", arrival="DXB")
for flight in flights:
    print(f"{flight['flight_number']} - {flight['departure']}")
```

### 8️⃣ تقرير شامل
```python
report = agent.generate_booking_report()
print(report['total_revenue'])
print(report['revenue_by_cabin_class'])
```

## 📋 درجات السفر المتاحة

| الدرجة | allowance الأمتعة | المميزات |
|--------|-------------------|----------|
| Economy | 23 كجم | قياسي |
| Premium Economy | 32 كجم | مساحة إضافية |
| Business | 40 كجم | صالة انتظار، أولوية الصعود |
| First Class | 50 كجم | جميع المميزات الفاخرة |

## 🏛️ الأنظمة والامتثال

الوكيل متوافق مع:
- ✅ IATA (الاتحاد الدولي للنقل الجوي)
- ✅ ICAO (منظمة الطيران المدني الدولي)
- ✅ GDPR (حماية البيانات الأوروبية)
- ✅ معايير السلامة الجوية

## 📊 سياسة الإلغاء

| الوقت قبل المغادرة | رسوم الإلغاء |
|---------------------|-------------|
| أكثر من 7 أيام | 10% |
| 3-7 أيام | 25% |
| 1-3 أيام | 50% |
| أقل من 24 ساعة | 75% |

## 🎯 الأوامر المتاحة

```
╔══════════════════════════════════════════════════════════════════╗
║         AI Aviation Systems Agent - CEO Level Commands           ║
╠══════════════════════════════════════════════════════════════════╣
║  📝 create_booking(passenger_data, flight_numbers, cabin_class)  ║
║  ✏️  modify_booking(booking_id, modifications)                   ║
║  ❌  cancel_booking(booking_id, reason)                          ║
║  🔍  get_booking(booking_id)                                     ║
║  📊  get_ceo_dashboard()                                         ║
║  ✈️  get_flight_schedule(departure, arrival)                     ║
║  📋  generate_booking_report()                                   ║
║  🔎  search_bookings(email, status)                              ║
╚══════════════════════════════════════════════════════════════════╝
```

## 💡 رؤى CEO الاستراتيجية

الوكيل يوفر رؤى حول:
- اتجاهات السوق الطيران
- متطلبات الامتثال التنظيمي
- تحسين الإيرادات
- كفاءة العمليات

## 📝 ترخيص

هذا المشروع للأغراض التعليمية والتجريبية.

---

**تم التطوير بواسطة:** AI Aviation Systems  
**الإصدار:** 1.0  
**اللغات:** العربية / English
