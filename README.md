# مكتبة zenithauth للغة APL

مكتبة zenithauth للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `zenithauth`.

## التثبيت

```
عمار مكتبة تحميل zenithauth
```

أو من داخل مشروعك:

```apl
استورد zenithauth
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `zenithauth`، فلازم تكون متسطبة:

```
pip install zenithauth
```

## الكلمات اللي بتضيفها

**34 عنصراً عربياً** (الدوال: 34، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `زينيثاوث_إعداد_زينيث_سيتينجس` | `zenithauth.config.ZenithSettings` | دالة |
| `زينيثاوث_بروتوكولس_وسير_ريبو_وسير_ريبوسيتوري_بروتوكول` | `zenithauth.protocols.user_repo.UserRepositoryProtocol` | دالة |
| `زينيثاوث_بروتوكولس_وسير_ريبو_وسير_ريبوسيتوري_بروتوكول_جلب_حسب_يد` | `zenithauth.protocols.user_repo.UserRepositoryProtocol.get_by_id` | دالة |
| `زينيثاوث_بروتوكولس_وسير_ريبو_وسير_ريبوسيتوري_بروتوكول_جلب_حسب_يميل` | `zenithauth.protocols.user_repo.UserRepositoryProtocol.get_by_email` | دالة |
| `زينيثاوث_بروتوكولس_وسير_ريبو_وسير_ريبوسيتوري_بروتوكول_ساف_وسير` | `zenithauth.protocols.user_repo.UserRepositoryProtocol.save_user` | دالة |
| `زينيثاوث_كور_اوثوريزير_اوثوريزير` | `zenithauth.core.authorizer.Authorizer` | دالة |
| `زينيثاوث_كور_اوثوريزير_اوثوريزير_فاليدات_ونيرشيب` | `zenithauth.core.authorizer.Authorizer.validate_ownership` | دالة |
| `زينيثاوث_كور_اوثوريزير_اوثوريزير_يملك_أي_رول` | `zenithauth.core.authorizer.Authorizer.has_any_role` | دالة |
| `زينيثاوث_كور_اوثوريزير_اوثوريزير_يملك_رول` | `zenithauth.core.authorizer.Authorizer.has_role` | دالة |
| `زينيثاوث_كور_اوثوريزير_ينسوفيسينت_بيرميسيونس_خطأ` | `zenithauth.core.authorizer.InsufficientPermissionsError` | دالة |
| `زينيثاوث_كور_بوليسي_باسورد_بوليسي` | `zenithauth.core.policy.PasswordPolicy` | دالة |
| `زينيثاوث_كور_بوليسي_باسورد_بوليسي_فاليدات` | `zenithauth.core.policy.PasswordPolicy.validate` | دالة |
| `زينيثاوث_كور_بوليسي_ضعيف_باسورد_خطأ` | `zenithauth.core.policy.WeakPasswordError` | دالة |
| `زينيثاوث_كور_توكينس_توكين_زوج` | `zenithauth.core.tokens.TokenPair` | دالة |
| `زينيثاوث_كور_توكينس_توكين_ماناجير` | `zenithauth.core.tokens.TokenManager` | دالة |
| `زينيثاوث_كور_توكينس_توكين_ماناجير_إنشاء_توكين` | `zenithauth.core.tokens.TokenManager.create_token` | دالة |
| `زينيثاوث_كور_توكينس_توكين_ماناجير_جينيرات_اوث_توكينس` | `zenithauth.core.tokens.TokenManager.generate_auth_tokens` | دالة |
| `زينيثاوث_كور_توكينس_توكين_ماناجير_ديكود_توكين` | `zenithauth.core.tokens.TokenManager.decode_token` | دالة |
| `زينيثاوث_كور_ريفوكاتيون_ريفوكاتيون_ستور` | `zenithauth.core.revocation.RevocationStore` | دالة |
| `زينيثاوث_كور_ريفوكاتيون_ريفوكاتيون_ستور_ريفوك` | `zenithauth.core.revocation.RevocationStore.revoke` | دالة |
| `زينيثاوث_كور_ريفوكاتيون_ريفوكاتيون_ستور_هل_ريفوكيد` | `zenithauth.core.revocation.RevocationStore.is_revoked` | دالة |
| `زينيثاوث_كور_سيكوريتي_سيكوريتي_هاندلير` | `zenithauth.core.security.SecurityHandler` | دالة |
| `زينيثاوث_كور_سيكوريتي_سيكوريتي_هاندلير_فيريفي_باسورد` | `zenithauth.core.security.SecurityHandler.verify_password` | دالة |
| `زينيثاوث_كور_سيكوريتي_سيكوريتي_هاندلير_هاش_باسورد` | `zenithauth.core.security.SecurityHandler.hash_password` | دالة |
| `زينيثاوث_كور_لوجير_سيتوب_لوجير` | `zenithauth.core.logger.setup_logger` | دالة |
| `زينيثاوث_كور_يدينتيتي_وسير_أساس` | `zenithauth.core.identity.UserBase` | دالة |
| `زينيثاوث_كور_يدينتيتي_وسير_إنشاء` | `zenithauth.core.identity.UserCreate` | دالة |
| `زينيثاوث_كور_يدينتيتي_وسير_اقرأ` | `zenithauth.core.identity.UserRead` | دالة |
| `زينيثاوث_كور_يدينتيتي_وسير_ين_DB` | `zenithauth.core.identity.UserInDB` | دالة |
| `زينيثاوث_كور_يكسيبتيونس_توكين_منتهي_خطأ` | `zenithauth.core.exceptions.TokenExpiredError` | دالة |
| `زينيثاوث_كور_يكسيبتيونس_ريفوكيد_توكين_خطأ` | `zenithauth.core.exceptions.RevokedTokenError` | دالة |
| `زينيثاوث_كور_يكسيبتيونس_زينيث_اوث_خطأ` | `zenithauth.core.exceptions.ZenithAuthError` | دالة |
| `زينيثاوث_كور_يكسيبتيونس_ينسوفيسينت_بيرميسيونس_خطأ` | `zenithauth.core.exceptions.InsufficientPermissionsError` | دالة |
| `زينيثاوث_كور_يكسيبتيونس_ينفاليد_كريدينتيالس_خطأ` | `zenithauth.core.exceptions.InvalidCredentialsError` | دالة |
