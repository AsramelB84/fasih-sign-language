# نقل فصيح إلى MIT App Inventor وإصدار APK

## المسار المعتمد

سيستخدم المشروع مكوّن `WebViewer` لتشغيل صفحة `tm_bridge.html`، لأنها تحتوي على كود Teachable Machine والكاميرا وتعيد النتيجة إلى App Inventor عبر `WebViewString`. توثق MIT App Inventor هذا الأسلوب للتواصل بين JavaScript وWebViewer. يوجد أيضًا امتداد رسمي باسم `TeachableMachine.aix` داخل مجلد `extensions` للمقارنة أو لمسار بديل.

## مكونات Screen1

أضفوا المكونات التالية:

- `WebViewer1`: يملأ الشاشة، وفعّل JavaScript، واسمح بالوصول إلى الكاميرا.
- `LabelTitle`: فصيح.
- `ButtonArabic`: العربية.
- `ButtonFrench`: Français.
- `ButtonStart`: تشغيل الكاميرا.
- `ButtonStop`: إيقاف.
- `LabelPrediction`: نتيجة التعرف.
- `LabelConfidence`: درجة الثقة.
- `Notifier1`.

ارفعوا `tm_bridge.html` إلى Media. إذا كان النموذج مستضافًا على رابط عام، اضبطوا `HomeUrl` على:

```text
file:///android_asset/tm_bridge.html?model=MODEL_BASE_URL
```

استبدلوا `MODEL_BASE_URL` برابط مجلد النموذج الذي يحتوي على `model.json` و`metadata.json`، مع إبقاء الشرطة المائلة الأخيرة. يحتاج النموذج والكاميرا إلى اتصال مناسب عند الاختبار.

## البلوكات الأساسية

```text
when Screen1.Initialize
  set WebViewer1.HomeUrl to "file:///android_asset/tm_bridge.html?model=MODEL_BASE_URL"
  call WebViewer1.GoHome
```

```text
when ButtonStart.Click
  call WebViewer1.GoHome
```

```text
when ButtonArabic.Click
  set WebViewer1.WebViewString to "{\"command\":\"language\",\"value\":\"ar\"}"

when ButtonFrench.Click
  set WebViewer1.WebViewString to "{\"command\":\"language\",\"value\":\"fr\"}"
```

```text
when WebViewer1.WebViewStringChange(value)
  set result to call Web.JSONTextDecode(value)
  if lookup in pairs result "event" = "prediction"
    set LabelPrediction.Text to lookup in pairs result "arabic"
    set LabelConfidence.Text to join("الثقة: ", round(lookup in pairs result "confidence" * 100), "%")
  if lookup in pairs result "event" = "error"
    call Notifier1.ShowAlert(lookup in pairs result "message")
```

> أسماء بعض بلوكات JSON تختلف حسب المكوّن أو الإضافة المستخدمة. يمكن في النسخة الأولى عرض قيمة `WebViewString` كاملة داخل Label للتأكد من الاتصال، ثم تحليل JSON في البلوكات.

## إعداد النموذج

أنشئوا في Teachable Machine مشروع Image Project، ثم صدّروا النموذج بصيغة TensorFlow.js واستضيفوا مجلده بحيث يكون الوصول العام إلى:

```text
MODEL_BASE_URL/model.json
MODEL_BASE_URL/metadata.json
```

يجب أن تكون أسماء الفئات التقنية مطابقة للأسماء التالية:

`SALAM`, `THANK_YOU`, `YES`, `NO`, `PLEASE`, `NEED_HELP`, `REPEAT`, `UNKNOWN`.

## اختبار APK

اختبروا أولًا داخل Companion، ثم صدّروا APK. على الهاتف أو المحاكي:

1. امنحوا إذن الكاميرا.
2. افتحوا شاشة التعرف.
3. تحققوا من ظهور `ready`.
4. نفّذوا إشارة صحيحة.
5. نفّذوا وضعية غير معروفة وتحققوا من ظهور إعادة المحاولة.
6. اختبروا العربية والفرنسية.
7. سجّلوا أي اختلاف بين Companion وAPK النهائي.

## ما ينقص قبل البناء النهائي

لا يمكن تثبيت رابط نموذج حقيقي داخل التطبيق قبل وجود نموذج Teachable Machine مصدّر. إلى أن يتم ذلك، تبقى الصفحة جاهزة وتعرض رسالة تطلب `MODEL_BASE_URL` بدل تشغيل نموذج وهمي.
