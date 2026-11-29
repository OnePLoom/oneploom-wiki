"""합성 관측에서 필요한 SECURITY_INFORMATION 정의.

SDK 전체를 복제하지 않는다. 제품의 기존 정의는 실행부에서 재사용한다.
출처: Microsoft SECURITY_INFORMATION 문서와 WinSDK winnt.h.
https://learn.microsoft.com/en-us/windows/win32/secauthz/security-information
https://github.com/microsoft/win32metadata/blob/main/generation/WinSDK/RecompiledIdlHeaders/um/winnt.h
"""

OWNER_SECURITY_INFORMATION = 0x00000001
GROUP_SECURITY_INFORMATION = 0x00000002
SACL_SECURITY_INFORMATION = 0x00000008
LABEL_SECURITY_INFORMATION = 0x00000010
PROTECTED_DACL_SECURITY_INFORMATION = 0x80000000
UNPROTECTED_DACL_SECURITY_INFORMATION = 0x20000000
SE_DACL_PROTECTED = 0x1000
SE_FILE_OBJECT = 1  # SE_OBJECT_TYPE, AccCtrl.h.
SDDL_REVISION_1 = 1  # SDDL.h의 보안 설명자 문자열 형식.
