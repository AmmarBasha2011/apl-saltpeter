Last updated: 2026-12-08

# مكتبة saltpeter للغة APL

مكتبة saltpeter للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `saltpeter`.

## التثبيت

```
عمار مكتبة تحميل saltpeter
```

أو من داخل مشروعك:

```apl
استورد saltpeter
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `saltpeter`، فلازم تكون متسطبة:

```
pip install saltpeter
```

## الكلمات اللي بتضيفها

**37 عنصراً عربياً** (الدوال: 37، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سالتبيتير_غلاف_شغّل_كوماند_اند_تدفق` | `saltpeter.wrapper.run_command_and_stream` | دالة |
| `سالتبيتير_غلاف_مين` | `saltpeter.wrapper.main` | دالة |
| `سالتبيتير_ماتشينيس_يندبوينت_بدء_ويبسوكيت_سيرفير` | `saltpeter.machines_endpoint.start_websocket_server` | دالة |
| `سالتبيتير_ماتشينيس_يندبوينت_ويب_سوكيت_جوب_سيرفير` | `saltpeter.machines_endpoint.WebSocketJobServer` | دالة |
| `سالتبيتير_ماتشينيس_يندبوينت_ويب_سوكيت_جوب_سيرفير_بدء_سيرفير` | `saltpeter.machines_endpoint.WebSocketJobServer.start_server` | دالة |
| `سالتبيتير_ماتشينيس_يندبوينت_ويب_سوكيت_جوب_سيرفير_تشيك_كوماندس` | `saltpeter.machines_endpoint.WebSocketJobServer.check_commands` | دالة |
| `سالتبيتير_ماتشينيس_يندبوينت_ويب_سوكيت_جوب_سيرفير_ديبوج_برينت` | `saltpeter.machines_endpoint.WebSocketJobServer.debug_print` | دالة |
| `سالتبيتير_ماتشينيس_يندبوينت_ويب_سوكيت_جوب_سيرفير_سيند_حالة_حدّث` | `saltpeter.machines_endpoint.WebSocketJobServer.send_state_update` | دالة |
| `سالتبيتير_ماتشينيس_يندبوينت_ويب_سوكيت_جوب_سيرفير_شغّل` | `saltpeter.machines_endpoint.WebSocketJobServer.run` | دالة |
| `سالتبيتير_ماتشينيس_يندبوينت_ويب_سوكيت_جوب_سيرفير_هاندل_كلينت` | `saltpeter.machines_endpoint.WebSocketJobServer.handle_client` | دالة |
| `سالتبيتير_مين_بارسيكرون` | `saltpeter.main.parsecron` | دالة |
| `سالتبيتير_مين_بروسيس_غلاف_ريسولتس` | `saltpeter.main.process_wrapper_results` | دالة |
| `سالتبيتير_مين_بروسيس_كارياج_ريتورنس` | `saltpeter.main.process_carriage_returns` | دالة |
| `سالتبيتير_مين_بروسيستارت` | `saltpeter.main.processstart` | دالة |
| `سالتبيتير_مين_بروسيسريسولتس` | `saltpeter.main.processresults` | دالة |
| `سالتبيتير_مين_بروسيسريسولتس_ويبسوكيت` | `saltpeter.main.processresults_websocket` | دالة |
| `سالتبيتير_مين_جيتيميلين` | `saltpeter.main.gettimeline` | دالة |
| `سالتبيتير_مين_ديبوج_برينت` | `saltpeter.main.debug_print` | دالة |
| `سالتبيتير_مين_ديبوجلوج` | `saltpeter.main.debuglog` | دالة |
| `سالتبيتير_مين_ريدكونفيج` | `saltpeter.main.readconfig` | دالة |
| `سالتبيتير_مين_سجل` | `saltpeter.main.log` | دالة |
| `سالتبيتير_مين_شغّل` | `saltpeter.main.run` | دالة |
| `سالتبيتير_مين_مين` | `saltpeter.main.main` | دالة |
| `سالتبيتير_مين_هاندل_غلاف_فيلور` | `saltpeter.main.handle_wrapper_failure` | دالة |
| `سالتبيتير_وي_يندبوينت_UI_يندبوينت` | `saltpeter.ui_endpoint.UIEndpoint` | دالة |
| `سالتبيتير_وي_يندبوينت_UI_يندبوينت_بدء_سيرفيرس` | `saltpeter.ui_endpoint.UIEndpoint.start_servers` | دالة |
| `سالتبيتير_وي_يندبوينت_UI_يندبوينت_برودكاست_وبداتيس` | `saltpeter.ui_endpoint.UIEndpoint.broadcast_updates` | دالة |
| `سالتبيتير_وي_يندبوينت_UI_يندبوينت_ديبوج_برينت` | `saltpeter.ui_endpoint.UIEndpoint.debug_print` | دالة |
| `سالتبيتير_وي_يندبوينت_UI_يندبوينت_سيند_بيانات_هتب` | `saltpeter.ui_endpoint.UIEndpoint.send_data_http` | دالة |
| `سالتبيتير_وي_يندبوينت_UI_يندبوينت_شغّل` | `saltpeter.ui_endpoint.UIEndpoint.run` | دالة |
| `سالتبيتير_وي_يندبوينت_UI_يندبوينت_هاندل_إعداد` | `saltpeter.ui_endpoint.UIEndpoint.handle_config` | دالة |
| `سالتبيتير_وي_يندبوينت_UI_يندبوينت_هاندل_تيميلين` | `saltpeter.ui_endpoint.UIEndpoint.handle_timeline` | دالة |
| `سالتبيتير_وي_يندبوينت_UI_يندبوينت_هاندل_خيارات` | `saltpeter.ui_endpoint.UIEndpoint.handle_options` | دالة |
| `سالتبيتير_وي_يندبوينت_UI_يندبوينت_هاندل_رونينج` | `saltpeter.ui_endpoint.UIEndpoint.handle_running` | دالة |
| `سالتبيتير_وي_يندبوينت_UI_يندبوينت_هاندل_فيرسيون` | `saltpeter.ui_endpoint.UIEndpoint.handle_version` | دالة |
| `سالتبيتير_وي_يندبوينت_UI_يندبوينت_هاندل_ويبسوكيت_هتب` | `saltpeter.ui_endpoint.UIEndpoint.handle_websocket_http` | دالة |
| `سالتبيتير_وي_يندبوينت_بدء` | `saltpeter.ui_endpoint.start` | دالة |
