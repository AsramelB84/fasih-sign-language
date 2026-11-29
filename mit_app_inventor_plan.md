# مخطط MIT App Inventor — فصيح

## المكونات المقترحة

### Screen1 — الرئيسية

- `VerticalArrangementMain`
- `LabelTitle`: فصيح
- `LabelSubtitle`: إشارة عربية، تواصل أقرب
- `ButtonRecognize`: تعرّف على إشارة
- `ButtonReply`: اختر عبارة عربية
- `ButtonAbout`: عن التطبيق
- `LabelNotice`: نموذج أولي محدود للتعلم، وليس مترجمًا شاملًا.

### وضع التعرف

يمكن تنفيذه في شاشة ثانية أو داخل ترتيب يظهر ويختفي:

- `Camera1` أو مكوّن الكاميرا الذي يتطلبه امتداد النموذج.
- `ImagePreview`
- `ButtonCapture`
- `LabelPrediction`
- `LabelConfidence`
- `ButtonRetry`
- `ButtonBack`

### وضع الرد

- `ListViewCategories`: التحية، الحوار، المساعدة، المدرسة.
- `SpinnerReply` أو أزرار كبيرة للعبارات المعتمدة.
- `VideoPlayerReply`
- `LabelReplyText`
- `ButtonStop`
- `ButtonBack`

## اختيار لغة العرض

أضيفوا `SwitchLanguage` أو زرين: «العربية» و«Français». اجعلوا العربية هي الاختيار الافتراضي. بعد التعرف، يعرض التطبيق الرسالة العربية، ثم يعرض الفرنسية عند اختيارها. خزّنوا الرسالتين في قوائم متطابقة أو في TinyDB، ولا تغيّروا اسم فئة النموذج عند تغيير اللغة.

```text
when SwitchLanguage.Changed
  if SwitchLanguage.On
    set LabelPrediction.Text to french_for_label(last_label)
  else
    set LabelPrediction.Text to arabic_for_label(last_label)
```

## منطق البلوكات

### فتح وضع التعرف

```text
when ButtonRecognize.Click
  set main arrangement.Visible to false
  set recognize arrangement.Visible to true
  set Prediction.Text to "وجّه الكاميرا إلى إشارة واحدة ثابتة"
```

### التقاط وتحليل الصورة

```text
when ButtonCapture.Click
  call Camera1.TakePicture

when Camera1.AfterPicture(image)
  set ImagePreview.Picture to image
  call Classifier1.ClassifyImage(image)
```

> اسم المكوّن والبلوك النهائي يعتمدان على الامتداد أو طريقة الربط التي ستعتمدونها. لا تكتبوا اسم امتداد غير مختبر؛ اختبروا أولًا على الهاتف.

### استقبال النتيجة

```text
when Classifier1.GotResult(label, confidence)
  if confidence >= 0.75 and label != "UNKNOWN"
    set Prediction.Text to label_arabic(label)
    set Confidence.Text to join("الثقة: ", round(confidence * 100), "%")
  else
    set Prediction.Text to "لم أتعرف بوضوح، أعد المحاولة"
    set Confidence.Text to ""
```

أنشئوا إجراءً اسمه `label_arabic` يعيد الرسالة العربية المقابلة لكل فئة وفق ملف `labels.csv`. مثال:

```text
SALAM → السلام عليكم
THANK_YOU → شكرًا
YES → نعم
NO → لا
NEED_HELP → أحتاج مساعدة
WANT_TO_LEARN → أريد أن أتعلم
ARABIC_IS_BEAUTIFUL → اللغة العربية جميلة
أي قيمة أخرى → غير معروف
```

### اختيار الرد وتشغيل الفيديو

```text
when SpinnerReply.AfterSelecting(selection)
  set VideoPlayerReply.Source to asset_for_arabic(selection)
  set LabelReplyText.Text to selection
  call VideoPlayerReply.Start
```

ينبغي أن يعيد الإجراء `asset_for_arabic` اسم الملف المناسب من القائمة، مثل `salam.mp4` أو `thank_you.mp4`. لا تضيفوا فيديو للعبارة إلا بعد اعتماد الإشارة وتصويرها بموافقة.

## قواعد واجهة الاستخدام

- أزرار كبيرة ونص عربي واضح.
- اعرضوا التصنيفات بدل قائمة طويلة منذ البداية.
- لا تعرضوا أكثر من نتيجة واثقة واحدة.
- لا تشغّلوا الفيديو تلقائيًا قبل أن يختار المستخدم العبارة.
- أضيفوا زر إعادة المحاولة دائمًا.
- اختبروا اتجاه النص العربي على هاتف فعلي، وكذلك إذن الكاميرا بعد تصدير APK.
