"""مولّد تلقائياً — مكتبة mock_ssh_server لـ APL.

مكتبة mockssh للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mockssh، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MOCK_SSH_SERVER_FUNCS = {
    "موكسش_تيست_ستريمينج_أول_وسير": "mockssh.test_streaming.first_user",
    "موكسش_تيست_ستريمينج_تيست_ستدين_إلى_ستداوت": "mockssh.test_streaming.test_stdin_to_stdout",
    "موكسش_تيست_ستريمينج_تيست_ستدين_إلى_ستدير": "mockssh.test_streaming.test_stdin_to_stderr",
    "موكسش_تيست_ستريمينج_تيست_ستريمينج_اوتبوت": "mockssh.test_streaming.test_streaming_output",
    "موكسش_تيست_ستريمينج_ستريمينج_تيست": "mockssh.test_streaming.streaming_test",
    "موكسش_تيست_ستريمينج_عشوائي_نص": "mockssh.test_streaming.random_string",
    "موكسش_تيست_سفتب_تيست_احذف": "mockssh.test_sftp.test_remove",
    "موكسش_تيست_سفتب_تيست_بوت": "mockssh.test_sftp.test_put",
    "موكسش_تيست_سفتب_تيست_تشمود": "mockssh.test_sftp.test_chmod",
    "موكسش_تيست_سفتب_تيست_تشون": "mockssh.test_sftp.test_chown",
    "موكسش_تيست_سفتب_تيست_جلب": "mockssh.test_sftp.test_get",
    "موكسش_تيست_سفتب_تيست_رمدير": "mockssh.test_sftp.test_rmdir",
    "موكسش_تيست_سفتب_تيست_رينام": "mockssh.test_sftp.test_rename",
    "موكسش_تيست_سفتب_تيست_سيملينك": "mockssh.test_sftp.test_symlink",
    "موكسش_تيست_سفتب_تيست_لستات": "mockssh.test_sftp.test_lstat",
    "موكسش_تيست_سفتب_تيست_ليستدير": "mockssh.test_sftp.test_listdir",
    "موكسش_تيست_سفتب_تيست_مكدير": "mockssh.test_sftp.test_mkdir",
    "موكسش_تيست_سفتب_تيست_هاندل_حالة": "mockssh.test_sftp.test_handle_stat",
    "موكسش_تيست_سفتب_تيست_ونلينك": "mockssh.test_sftp.test_unlink",
    "موكسش_تيست_سفتب_فيليس_يكوال": "mockssh.test_sftp.files_equal",
    "موكسش_تيست_سيرفير_تيست_أضف_وسير": "mockssh.test_server.test_add_user",
    "موكسش_تيست_سيرفير_تيست_سش_سيسيون": "mockssh.test_server.test_ssh_session",
    "موكسش_تيست_سيرفير_تيست_سش_فيليد_كوماندس": "mockssh.test_server.test_ssh_failed_commands",
    "موكسش_تيست_سيرفير_تيست_مولتيبل_كونيكتيونس_1": "mockssh.test_server.test_multiple_connections1",
    "موكسش_تيست_سيرفير_تيست_مولتيبل_كونيكتيونس_2": "mockssh.test_server.test_multiple_connections2",
    "موكسش_تيست_سيرفير_تيست_مولتيبل_كونيكتيونس_3": "mockssh.test_server.test_multiple_connections3",
    "موكسش_تيست_سيرفير_تيست_مولتيبل_كونيكتيونس_4": "mockssh.test_server.test_multiple_connections4",
    "موكسش_تيست_سيرفير_تيست_مولتيبل_كونيكتيونس_5": "mockssh.test_server.test_multiple_connections5",
    "موكسش_تيست_سيرفير_تيست_وفيروريت_هاندلير": "mockssh.test_server.test_overwrite_handler",
    "موكسش_تيست_سيرفير_تيست_ينفاليد_وسير": "mockssh.test_server.test_invalid_user",
    "موكسش_ستريمينج_تدفق": "mockssh.streaming.Stream",
    "موكسش_ستريمينج_تدفق_ترانسفير": "mockssh.streaming.Stream.transfer",
    "موكسش_ستريمينج_تدفق_ترانسفير_2": "mockssh.streaming.StreamTransfer",
    "موكسش_ستريمينج_تدفق_ترانسفير_بروسيس_إلى_سش": "mockssh.streaming.StreamTransfer.process_to_ssh",
    "موكسش_ستريمينج_تدفق_ترانسفير_ترانسفير": "mockssh.streaming.StreamTransfer.transfer",
    "موكسش_ستريمينج_تدفق_ترانسفير_درين": "mockssh.streaming.StreamTransfer.drain",
    "موكسش_ستريمينج_تدفق_ترانسفير_ريدي_ستريمس": "mockssh.streaming.StreamTransfer.ready_streams",
    "موكسش_ستريمينج_تدفق_ترانسفير_سش_إلى_بروسيس": "mockssh.streaming.StreamTransfer.ssh_to_process",
    "موكسش_ستريمينج_تدفق_ترانسفير_شغّل": "mockssh.streaming.StreamTransfer.run",
    "موكسش_ستريمينج_تدفق_درين": "mockssh.streaming.Stream.drain",
    "موكسش_سفتب_SFTP_سيرفير": "mockssh.sftp.SFTPServer",
    "موكسش_سفتب_SFTP_سيرفير_ينتيرفاك": "mockssh.sftp.SFTPServerInterface",
    "موكسش_سفتب_SFTP_سيرفير_ينتيرفاك_احذف": "mockssh.sftp.SFTPServerInterface.remove",
    "موكسش_سفتب_SFTP_سيرفير_ينتيرفاك_افتح": "mockssh.sftp.SFTPServerInterface.open",
    "موكسش_سفتب_SFTP_سيرفير_ينتيرفاك_تشاتر": "mockssh.sftp.SFTPServerInterface.chattr",
    "موكسش_سفتب_SFTP_سيرفير_ينتيرفاك_حالة": "mockssh.sftp.SFTPServerInterface.stat",
    "موكسش_سفتب_SFTP_سيرفير_ينتيرفاك_رمدير": "mockssh.sftp.SFTPServerInterface.rmdir",
    "موكسش_سفتب_SFTP_سيرفير_ينتيرفاك_رينام": "mockssh.sftp.SFTPServerInterface.rename",
    "موكسش_سفتب_SFTP_سيرفير_ينتيرفاك_سيسيون_ستارتيد": "mockssh.sftp.SFTPServerInterface.session_started",
    "موكسش_سفتب_SFTP_سيرفير_ينتيرفاك_سيسيون_ينديد": "mockssh.sftp.SFTPServerInterface.session_ended",
    "موكسش_سفتب_SFTP_سيرفير_ينتيرفاك_سيملينك": "mockssh.sftp.SFTPServerInterface.symlink",
    "موكسش_سفتب_SFTP_سيرفير_ينتيرفاك_قائمة_فولدير": "mockssh.sftp.SFTPServerInterface.list_folder",
    "موكسش_سفتب_SFTP_سيرفير_ينتيرفاك_لستات": "mockssh.sftp.SFTPServerInterface.lstat",
    "موكسش_سفتب_SFTP_سيرفير_ينتيرفاك_مكدير": "mockssh.sftp.SFTPServerInterface.mkdir",
    "موكسش_سفتب_SFTP_هاندل": "mockssh.sftp.SFTPHandle",
    "موكسش_سفتب_SFTP_هاندل_حالة": "mockssh.sftp.SFTPHandle.stat",
    "موكسش_سفتب_ريتورنس_سفتب_خطأ": "mockssh.sftp.returns_sftp_error",
    "موكسش_سيرفير_سيرفير": "mockssh.server.Server",
    "موكسش_سيرفير_سيرفير_أضف_وسير": "mockssh.server.Server.add_user",
    "موكسش_سيرفير_سيرفير_كلينت": "mockssh.server.Server.client",
    "موكسش_سيرفير_هاندلير": "mockssh.server.Handler",
    "موكسش_سيرفير_هاندلير_تشيك_اوث_بوبليكي": "mockssh.server.Handler.check_auth_publickey",
    "موكسش_سيرفير_هاندلير_تشيك_تشانيل_ريكويست": "mockssh.server.Handler.check_channel_request",
    "موكسش_سيرفير_هاندلير_تشيك_تشانيل_يكسيك_ريكويست": "mockssh.server.Handler.check_channel_exec_request",
    "موكسش_سيرفير_هاندلير_جلب_الويد_اوثس": "mockssh.server.Handler.get_allowed_auths",
    "موكسش_سيرفير_هاندلير_شغّل": "mockssh.server.Handler.run",
    "موكسش_سيرفير_هاندلير_هاندل_كلينت": "mockssh.server.Handler.handle_client",
}

MOCK_SSH_SERVER_CONSTS = {
    "موكسش_ستريمينج_تدفق_ترانسفير_بوفير_SIZE": "mockssh.streaming.StreamTransfer.BUFFER_SIZE",
    "موكسش_سفتب_EPERM": "mockssh.sftp.EPERM",
    "موكسش_سفتب_EROFS": "mockssh.sftp.EROFS",
    "موكسش_سفتب_يدكوت": "mockssh.sftp.EDQUOT",
    "موكسش_سفتب_يكسيس": "mockssh.sftp.EACCES",
    "موكسش_سفتب_ينوتدير": "mockssh.sftp.ENOTDIR",
    "موكسش_سفتب_ينوينت": "mockssh.sftp.ENOENT",
    "موكسش_سيرفير_سيرفير_KEY_PATH": "mockssh.server.SERVER_KEY_PATH",
}

IMPORT_MODULES = ['mockssh', 'mockssh.server', 'mockssh.sftp', 'mockssh.streaming', 'mockssh.test_server', 'mockssh.test_sftp', 'mockssh.test_streaming']
IMPORT_CHECK = r"(?<![\w.])(?:mockssh)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MOCK_SSH_SERVER_HELP = [
    "# mock_ssh_server - مكتبة mockssh للغة APL",
]

_MOCK_SSH_SERVER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mock_ssh_server_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MOCK_SSH_SERVER_CONSTS:
        return MOCK_SSH_SERVER_CONSTS[word]
    if word in MOCK_SSH_SERVER_FUNCS:
        return MOCK_SSH_SERVER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MOCK_SSH_SERVER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MOCK_SSH_SERVER_TOKEN.sub(_mock_ssh_server_replace, text)
