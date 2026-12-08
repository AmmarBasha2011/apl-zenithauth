"""مولّد تلقائياً — مكتبة zenithauth لـ APL.

مكتبة zenithauth للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية zenithauth، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ZENITHAUTH_FUNCS = {
    "زينيثاوث_إعداد_زينيث_سيتينجس": "zenithauth.config.ZenithSettings",
    "زينيثاوث_بروتوكولس_وسير_ريبو_وسير_ريبوسيتوري_بروتوكول": "zenithauth.protocols.user_repo.UserRepositoryProtocol",
    "زينيثاوث_بروتوكولس_وسير_ريبو_وسير_ريبوسيتوري_بروتوكول_جلب_حسب_يد": "zenithauth.protocols.user_repo.UserRepositoryProtocol.get_by_id",
    "زينيثاوث_بروتوكولس_وسير_ريبو_وسير_ريبوسيتوري_بروتوكول_جلب_حسب_يميل": "zenithauth.protocols.user_repo.UserRepositoryProtocol.get_by_email",
    "زينيثاوث_بروتوكولس_وسير_ريبو_وسير_ريبوسيتوري_بروتوكول_ساف_وسير": "zenithauth.protocols.user_repo.UserRepositoryProtocol.save_user",
    "زينيثاوث_كور_اوثوريزير_اوثوريزير": "zenithauth.core.authorizer.Authorizer",
    "زينيثاوث_كور_اوثوريزير_اوثوريزير_فاليدات_ونيرشيب": "zenithauth.core.authorizer.Authorizer.validate_ownership",
    "زينيثاوث_كور_اوثوريزير_اوثوريزير_يملك_أي_رول": "zenithauth.core.authorizer.Authorizer.has_any_role",
    "زينيثاوث_كور_اوثوريزير_اوثوريزير_يملك_رول": "zenithauth.core.authorizer.Authorizer.has_role",
    "زينيثاوث_كور_اوثوريزير_ينسوفيسينت_بيرميسيونس_خطأ": "zenithauth.core.authorizer.InsufficientPermissionsError",
    "زينيثاوث_كور_بوليسي_باسورد_بوليسي": "zenithauth.core.policy.PasswordPolicy",
    "زينيثاوث_كور_بوليسي_باسورد_بوليسي_فاليدات": "zenithauth.core.policy.PasswordPolicy.validate",
    "زينيثاوث_كور_بوليسي_ضعيف_باسورد_خطأ": "zenithauth.core.policy.WeakPasswordError",
    "زينيثاوث_كور_توكينس_توكين_زوج": "zenithauth.core.tokens.TokenPair",
    "زينيثاوث_كور_توكينس_توكين_ماناجير": "zenithauth.core.tokens.TokenManager",
    "زينيثاوث_كور_توكينس_توكين_ماناجير_إنشاء_توكين": "zenithauth.core.tokens.TokenManager.create_token",
    "زينيثاوث_كور_توكينس_توكين_ماناجير_جينيرات_اوث_توكينس": "zenithauth.core.tokens.TokenManager.generate_auth_tokens",
    "زينيثاوث_كور_توكينس_توكين_ماناجير_ديكود_توكين": "zenithauth.core.tokens.TokenManager.decode_token",
    "زينيثاوث_كور_ريفوكاتيون_ريفوكاتيون_ستور": "zenithauth.core.revocation.RevocationStore",
    "زينيثاوث_كور_ريفوكاتيون_ريفوكاتيون_ستور_ريفوك": "zenithauth.core.revocation.RevocationStore.revoke",
    "زينيثاوث_كور_ريفوكاتيون_ريفوكاتيون_ستور_هل_ريفوكيد": "zenithauth.core.revocation.RevocationStore.is_revoked",
    "زينيثاوث_كور_سيكوريتي_سيكوريتي_هاندلير": "zenithauth.core.security.SecurityHandler",
    "زينيثاوث_كور_سيكوريتي_سيكوريتي_هاندلير_فيريفي_باسورد": "zenithauth.core.security.SecurityHandler.verify_password",
    "زينيثاوث_كور_سيكوريتي_سيكوريتي_هاندلير_هاش_باسورد": "zenithauth.core.security.SecurityHandler.hash_password",
    "زينيثاوث_كور_لوجير_سيتوب_لوجير": "zenithauth.core.logger.setup_logger",
    "زينيثاوث_كور_يدينتيتي_وسير_أساس": "zenithauth.core.identity.UserBase",
    "زينيثاوث_كور_يدينتيتي_وسير_إنشاء": "zenithauth.core.identity.UserCreate",
    "زينيثاوث_كور_يدينتيتي_وسير_اقرأ": "zenithauth.core.identity.UserRead",
    "زينيثاوث_كور_يدينتيتي_وسير_ين_DB": "zenithauth.core.identity.UserInDB",
    "زينيثاوث_كور_يكسيبتيونس_توكين_منتهي_خطأ": "zenithauth.core.exceptions.TokenExpiredError",
    "زينيثاوث_كور_يكسيبتيونس_ريفوكيد_توكين_خطأ": "zenithauth.core.exceptions.RevokedTokenError",
    "زينيثاوث_كور_يكسيبتيونس_زينيث_اوث_خطأ": "zenithauth.core.exceptions.ZenithAuthError",
    "زينيثاوث_كور_يكسيبتيونس_ينسوفيسينت_بيرميسيونس_خطأ": "zenithauth.core.exceptions.InsufficientPermissionsError",
    "زينيثاوث_كور_يكسيبتيونس_ينفاليد_كريدينتيالس_خطأ": "zenithauth.core.exceptions.InvalidCredentialsError",
}

ZENITHAUTH_CONSTS = {
}

IMPORT_MODULES = ['zenithauth', 'zenithauth.config', 'zenithauth.core.authorizer', 'zenithauth.core.exceptions', 'zenithauth.core.identity', 'zenithauth.core.logger', 'zenithauth.core.policy', 'zenithauth.core.revocation', 'zenithauth.core.security', 'zenithauth.core.tokens', 'zenithauth.protocols.user_repo']
IMPORT_CHECK = r"(?<![\w.])(?:zenithauth)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ZENITHAUTH_HELP = [
    "# zenithauth - مكتبة zenithauth للغة APL",
]

_ZENITHAUTH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _zenithauth_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ZENITHAUTH_CONSTS:
        return ZENITHAUTH_CONSTS[word]
    if word in ZENITHAUTH_FUNCS:
        return ZENITHAUTH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ZENITHAUTH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ZENITHAUTH_TOKEN.sub(_zenithauth_replace, text)
