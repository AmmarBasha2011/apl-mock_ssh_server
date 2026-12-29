Last updated: 2026-12-07

# مكتبة mock_ssh_server للغة APL

مكتبة mockssh للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mockssh`.

## التثبيت

```
عمار مكتبة تحميل mock_ssh_server
```

أو من داخل مشروعك:

```apl
استورد mockssh
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `mockssh`، فلازم تكون متسطبة:

```
pip install mock-ssh-server
```

## الكلمات اللي بتضيفها

**75 عنصراً عربياً** (الدوال: 67، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `موكسش_تيست_ستريمينج_أول_وسير` | `mockssh.test_streaming.first_user` | دالة |
| `موكسش_تيست_ستريمينج_تيست_ستدين_إلى_ستداوت` | `mockssh.test_streaming.test_stdin_to_stdout` | دالة |
| `موكسش_تيست_ستريمينج_تيست_ستدين_إلى_ستدير` | `mockssh.test_streaming.test_stdin_to_stderr` | دالة |
| `موكسش_تيست_ستريمينج_تيست_ستريمينج_اوتبوت` | `mockssh.test_streaming.test_streaming_output` | دالة |
| `موكسش_تيست_ستريمينج_ستريمينج_تيست` | `mockssh.test_streaming.streaming_test` | دالة |
| `موكسش_تيست_ستريمينج_عشوائي_نص` | `mockssh.test_streaming.random_string` | دالة |
| `موكسش_تيست_سفتب_تيست_احذف` | `mockssh.test_sftp.test_remove` | دالة |
| `موكسش_تيست_سفتب_تيست_بوت` | `mockssh.test_sftp.test_put` | دالة |
| `موكسش_تيست_سفتب_تيست_تشمود` | `mockssh.test_sftp.test_chmod` | دالة |
| `موكسش_تيست_سفتب_تيست_تشون` | `mockssh.test_sftp.test_chown` | دالة |
| `موكسش_تيست_سفتب_تيست_جلب` | `mockssh.test_sftp.test_get` | دالة |
| `موكسش_تيست_سفتب_تيست_رمدير` | `mockssh.test_sftp.test_rmdir` | دالة |
| `موكسش_تيست_سفتب_تيست_رينام` | `mockssh.test_sftp.test_rename` | دالة |
| `موكسش_تيست_سفتب_تيست_سيملينك` | `mockssh.test_sftp.test_symlink` | دالة |
| `موكسش_تيست_سفتب_تيست_لستات` | `mockssh.test_sftp.test_lstat` | دالة |
| `موكسش_تيست_سفتب_تيست_ليستدير` | `mockssh.test_sftp.test_listdir` | دالة |
| `موكسش_تيست_سفتب_تيست_مكدير` | `mockssh.test_sftp.test_mkdir` | دالة |
| `موكسش_تيست_سفتب_تيست_هاندل_حالة` | `mockssh.test_sftp.test_handle_stat` | دالة |
| `موكسش_تيست_سفتب_تيست_ونلينك` | `mockssh.test_sftp.test_unlink` | دالة |
| `موكسش_تيست_سفتب_فيليس_يكوال` | `mockssh.test_sftp.files_equal` | دالة |
| `موكسش_تيست_سيرفير_تيست_أضف_وسير` | `mockssh.test_server.test_add_user` | دالة |
| `موكسش_تيست_سيرفير_تيست_سش_سيسيون` | `mockssh.test_server.test_ssh_session` | دالة |
| `موكسش_تيست_سيرفير_تيست_سش_فيليد_كوماندس` | `mockssh.test_server.test_ssh_failed_commands` | دالة |
| `موكسش_تيست_سيرفير_تيست_مولتيبل_كونيكتيونس_1` | `mockssh.test_server.test_multiple_connections1` | دالة |
| `موكسش_تيست_سيرفير_تيست_مولتيبل_كونيكتيونس_2` | `mockssh.test_server.test_multiple_connections2` | دالة |
| `موكسش_تيست_سيرفير_تيست_مولتيبل_كونيكتيونس_3` | `mockssh.test_server.test_multiple_connections3` | دالة |
| `موكسش_تيست_سيرفير_تيست_مولتيبل_كونيكتيونس_4` | `mockssh.test_server.test_multiple_connections4` | دالة |
| `موكسش_تيست_سيرفير_تيست_مولتيبل_كونيكتيونس_5` | `mockssh.test_server.test_multiple_connections5` | دالة |
| `موكسش_تيست_سيرفير_تيست_وفيروريت_هاندلير` | `mockssh.test_server.test_overwrite_handler` | دالة |
| `موكسش_تيست_سيرفير_تيست_ينفاليد_وسير` | `mockssh.test_server.test_invalid_user` | دالة |
| `موكسش_ستريمينج_تدفق` | `mockssh.streaming.Stream` | دالة |
| `موكسش_ستريمينج_تدفق_ترانسفير` | `mockssh.streaming.Stream.transfer` | دالة |
| `موكسش_ستريمينج_تدفق_ترانسفير_2` | `mockssh.streaming.StreamTransfer` | دالة |
| `موكسش_ستريمينج_تدفق_ترانسفير_بروسيس_إلى_سش` | `mockssh.streaming.StreamTransfer.process_to_ssh` | دالة |
| `موكسش_ستريمينج_تدفق_ترانسفير_ترانسفير` | `mockssh.streaming.StreamTransfer.transfer` | دالة |
| `موكسش_ستريمينج_تدفق_ترانسفير_درين` | `mockssh.streaming.StreamTransfer.drain` | دالة |
| `موكسش_ستريمينج_تدفق_ترانسفير_ريدي_ستريمس` | `mockssh.streaming.StreamTransfer.ready_streams` | دالة |
| `موكسش_ستريمينج_تدفق_ترانسفير_سش_إلى_بروسيس` | `mockssh.streaming.StreamTransfer.ssh_to_process` | دالة |
| `موكسش_ستريمينج_تدفق_ترانسفير_شغّل` | `mockssh.streaming.StreamTransfer.run` | دالة |
| `موكسش_ستريمينج_تدفق_درين` | `mockssh.streaming.Stream.drain` | دالة |
| `موكسش_سفتب_SFTP_سيرفير` | `mockssh.sftp.SFTPServer` | دالة |
| `موكسش_سفتب_SFTP_سيرفير_ينتيرفاك` | `mockssh.sftp.SFTPServerInterface` | دالة |
| `موكسش_سفتب_SFTP_سيرفير_ينتيرفاك_احذف` | `mockssh.sftp.SFTPServerInterface.remove` | دالة |
| `موكسش_سفتب_SFTP_سيرفير_ينتيرفاك_افتح` | `mockssh.sftp.SFTPServerInterface.open` | دالة |
| `موكسش_سفتب_SFTP_سيرفير_ينتيرفاك_تشاتر` | `mockssh.sftp.SFTPServerInterface.chattr` | دالة |
| `موكسش_سفتب_SFTP_سيرفير_ينتيرفاك_حالة` | `mockssh.sftp.SFTPServerInterface.stat` | دالة |
| `موكسش_سفتب_SFTP_سيرفير_ينتيرفاك_رمدير` | `mockssh.sftp.SFTPServerInterface.rmdir` | دالة |
| `موكسش_سفتب_SFTP_سيرفير_ينتيرفاك_رينام` | `mockssh.sftp.SFTPServerInterface.rename` | دالة |
| `موكسش_سفتب_SFTP_سيرفير_ينتيرفاك_سيسيون_ستارتيد` | `mockssh.sftp.SFTPServerInterface.session_started` | دالة |
| `موكسش_سفتب_SFTP_سيرفير_ينتيرفاك_سيسيون_ينديد` | `mockssh.sftp.SFTPServerInterface.session_ended` | دالة |
| `موكسش_سفتب_SFTP_سيرفير_ينتيرفاك_سيملينك` | `mockssh.sftp.SFTPServerInterface.symlink` | دالة |
| `موكسش_سفتب_SFTP_سيرفير_ينتيرفاك_قائمة_فولدير` | `mockssh.sftp.SFTPServerInterface.list_folder` | دالة |
| `موكسش_سفتب_SFTP_سيرفير_ينتيرفاك_لستات` | `mockssh.sftp.SFTPServerInterface.lstat` | دالة |
| `موكسش_سفتب_SFTP_سيرفير_ينتيرفاك_مكدير` | `mockssh.sftp.SFTPServerInterface.mkdir` | دالة |
| `موكسش_سفتب_SFTP_هاندل` | `mockssh.sftp.SFTPHandle` | دالة |
| `موكسش_سفتب_SFTP_هاندل_حالة` | `mockssh.sftp.SFTPHandle.stat` | دالة |
| `موكسش_سفتب_ريتورنس_سفتب_خطأ` | `mockssh.sftp.returns_sftp_error` | دالة |
| `موكسش_سيرفير_سيرفير` | `mockssh.server.Server` | دالة |
| `موكسش_سيرفير_سيرفير_أضف_وسير` | `mockssh.server.Server.add_user` | دالة |
| `موكسش_سيرفير_سيرفير_كلينت` | `mockssh.server.Server.client` | دالة |
| `موكسش_سيرفير_هاندلير` | `mockssh.server.Handler` | دالة |
| `موكسش_سيرفير_هاندلير_تشيك_اوث_بوبليكي` | `mockssh.server.Handler.check_auth_publickey` | دالة |
| `موكسش_سيرفير_هاندلير_تشيك_تشانيل_ريكويست` | `mockssh.server.Handler.check_channel_request` | دالة |
| `موكسش_سيرفير_هاندلير_تشيك_تشانيل_يكسيك_ريكويست` | `mockssh.server.Handler.check_channel_exec_request` | دالة |
| `موكسش_سيرفير_هاندلير_جلب_الويد_اوثس` | `mockssh.server.Handler.get_allowed_auths` | دالة |
| `موكسش_سيرفير_هاندلير_شغّل` | `mockssh.server.Handler.run` | دالة |
| `موكسش_سيرفير_هاندلير_هاندل_كلينت` | `mockssh.server.Handler.handle_client` | دالة |
| `موكسش_ستريمينج_تدفق_ترانسفير_بوفير_SIZE` | `mockssh.streaming.StreamTransfer.BUFFER_SIZE` | ثابت |
| `موكسش_سفتب_EPERM` | `mockssh.sftp.EPERM` | ثابت |
| `موكسش_سفتب_EROFS` | `mockssh.sftp.EROFS` | ثابت |
| `موكسش_سفتب_يدكوت` | `mockssh.sftp.EDQUOT` | ثابت |
| `موكسش_سفتب_يكسيس` | `mockssh.sftp.EACCES` | ثابت |
| `موكسش_سفتب_ينوتدير` | `mockssh.sftp.ENOTDIR` | ثابت |
| `موكسش_سفتب_ينوينت` | `mockssh.sftp.ENOENT` | ثابت |
| `موكسش_سيرفير_سيرفير_KEY_PATH` | `mockssh.server.SERVER_KEY_PATH` | ثابت |
