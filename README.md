# مكتبة assemblyline_service_client للغة APL

مكتبة assemblyline_service_client للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `assemblyline_service_client`.

## التثبيت

```
عمار مكتبة تحميل assemblyline_service_client
```

أو من داخل مشروعك:

```apl
استورد assemblyline_service_client
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `assemblyline_service_client`، فلازم تكون متسطبة:

```
pip install assemblyline-service-client
```

## الكلمات اللي بتضيفها

**25 عنصراً عربياً** (الدوال: 16، الثوابت: 9).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اسيمبليلين_سيرفيك_كلينت_تاسك_هاندلير_تاسك_هاندلير` | `assemblyline_service_client.task_handler.TaskHandler` | دالة |
| `اسيمبليلين_سيرفيك_كلينت_تاسك_هاندلير_تاسك_هاندلير_إيقاف` | `assemblyline_service_client.task_handler.TaskHandler.stop` | دالة |
| `اسيمبليلين_سيرفيك_كلينت_تاسك_هاندلير_تاسك_هاندلير_بدء` | `assemblyline_service_client.task_handler.TaskHandler.start` | دالة |
| `اسيمبليلين_سيرفيك_كلينت_تاسك_هاندلير_تاسك_هاندلير_تري_شغّل` | `assemblyline_service_client.task_handler.TaskHandler.try_run` | دالة |
| `اسيمبليلين_سيرفيك_كلينت_تاسك_هاندلير_تاسك_هاندلير_جلب_تاسك` | `assemblyline_service_client.task_handler.TaskHandler.get_task` | دالة |
| `اسيمبليلين_سيرفيك_كلينت_تاسك_هاندلير_تاسك_هاندلير_حدّث_سيرفيك_مانيفيست` | `assemblyline_service_client.task_handler.TaskHandler.update_service_manifest` | دالة |
| `اسيمبليلين_سيرفيك_كلينت_تاسك_هاندلير_تاسك_هاندلير_حمّل_سيرفيك_مانيفيست` | `assemblyline_service_client.task_handler.TaskHandler.load_service_manifest` | دالة |
| `اسيمبليلين_سيرفيك_كلينت_تاسك_هاندلير_تاسك_هاندلير_دونلود_ملف` | `assemblyline_service_client.task_handler.TaskHandler.download_file` | دالة |
| `اسيمبليلين_سيرفيك_كلينت_تاسك_هاندلير_تاسك_هاندلير_ريكويست_ويث_ريتريس` | `assemblyline_service_client.task_handler.TaskHandler.request_with_retries` | دالة |
| `اسيمبليلين_سيرفيك_كلينت_تاسك_هاندلير_تاسك_هاندلير_كلينوب_وركينج_ديريكتوري` | `assemblyline_service_client.task_handler.TaskHandler.cleanup_working_directory` | دالة |
| `اسيمبليلين_سيرفيك_كلينت_تاسك_هاندلير_تاسك_هاندلير_كونيكت_بيبيس` | `assemblyline_service_client.task_handler.TaskHandler.connect_pipes` | دالة |
| `اسيمبليلين_سيرفيك_كلينت_تاسك_هاندلير_تاسك_هاندلير_هاندل_تاسك_خطأ` | `assemblyline_service_client.task_handler.TaskHandler.handle_task_error` | دالة |
| `اسيمبليلين_سيرفيك_كلينت_تاسك_هاندلير_تاسك_هاندلير_هاندل_تاسك_نتيجة` | `assemblyline_service_client.task_handler.TaskHandler.handle_task_result` | دالة |
| `اسيمبليلين_سيرفيك_كلينت_تاسك_هاندلير_تاسك_هاندلير_هاندل_سيرفيك_كراش` | `assemblyline_service_client.task_handler.TaskHandler.handle_service_crash` | دالة |
| `اسيمبليلين_سيرفيك_كلينت_تاسك_هاندلير_تاسك_هاندلير_ينيتياليز_سيرفيك` | `assemblyline_service_client.task_handler.TaskHandler.initialize_service` | دالة |
| `اسيمبليلين_سيرفيك_كلينت_تاسك_هاندلير_سيرفيك_سيرفير_استثناء` | `assemblyline_service_client.task_handler.ServiceServerException` | دالة |
| `اسيمبليلين_سيرفيك_كلينت_تاسك_هاندلير_FILE_ريكويست_مهلة` | `assemblyline_service_client.task_handler.FILE_REQUEST_TIMEOUT` | ثابت |
| `اسيمبليلين_سيرفيك_كلينت_تاسك_هاندلير_TASK_ريكويست_مهلة` | `assemblyline_service_client.task_handler.TASK_REQUEST_TIMEOUT` | ثابت |
| `اسيمبليلين_سيرفيك_كلينت_تاسك_هاندلير_TASK_كومبليت_LIMIT` | `assemblyline_service_client.task_handler.TASK_COMPLETE_LIMIT` | ثابت |
| `اسيمبليلين_سيرفيك_كلينت_تاسك_هاندلير_افتراضي_API_KEY` | `assemblyline_service_client.task_handler.DEFAULT_API_KEY` | ثابت |
| `اسيمبليلين_سيرفيك_كلينت_تاسك_هاندلير_افتراضي_ريكويست_مهلة` | `assemblyline_service_client.task_handler.DEFAULT_REQUEST_TIMEOUT` | ثابت |
| `اسيمبليلين_سيرفيك_كلينت_تاسك_هاندلير_سوبورتيد_API` | `assemblyline_service_client.task_handler.SUPPORTED_API` | ثابت |
| `اسيمبليلين_سيرفيك_كلينت_تاسك_هاندلير_سيرفيك_READY_PATH` | `assemblyline_service_client.task_handler.SERVICE_READY_PATH` | ثابت |
| `اسيمبليلين_سيرفيك_كلينت_تاسك_هاندلير_شا256_REGEX_باتيرن` | `assemblyline_service_client.task_handler.SHA256_REGEX_PATTERN` | ثابت |
| `اسيمبليلين_سيرفيك_كلينت_تاسك_هاندلير_شوتدون_ثوانٍ_LIMIT` | `assemblyline_service_client.task_handler.SHUTDOWN_SECONDS_LIMIT` | ثابت |
